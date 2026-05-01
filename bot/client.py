import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv

import logging

log = logging.getLogger(__name__)

class BinanceAPIError(Exception):
    pass

class NetworkError(Exception):
    pass

class BinanceClient:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")
        self.base_url = "https://testnet.binancefuture.com"
        
        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY or API_SECRET missing from .env")
            
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        })

    def _sign(self, query_string: str) -> str:
        """generates the hmac sha256 signature binance wants"""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _request(self, method: str, endpoint: str, params: dict = None, signed: bool = False) -> dict:
        """does the actual http call and handles binance's weird errors"""
        params = params or {}
        
        if signed:
            params['timestamp'] = self.get_server_time()
            query_string = urlencode(params)
            params['signature'] = self._sign(query_string)

        url = f"{self.base_url}{endpoint}"
        
        # log without the signature cause that's basically a password
        safe_params = {k: v for k, v in params.items() if k != 'signature'}
        log.debug(f"{method} {endpoint} params={safe_params}")

        try:
            if method == "GET":
                resp = self.session.get(url, params=params, timeout=10)
            else:
                # binance expects data in query string or form data even for posts
                resp = self.session.post(url, data=params, timeout=10)
                
            resp.raise_for_status()
            data = resp.json()
            
            # binance returns 200 ok even when it's an error sometimes. classic.
            if isinstance(data, dict) and data.get("code", 0) < 0:
                msg = f"binance error {data['code']}: {data.get('msg', 'no message')}"
                log.error(msg)
                raise BinanceAPIError(msg)
                
            log.info(f"{method} {endpoint} returned ok")
            return data
            
        except requests.exceptions.HTTPError as e:
            # grab the real error from the body if possible
            try:
                err_data = e.response.json()
                msg = f"API Error {err_data.get('code')}: {err_data.get('msg')}"
            except Exception:
                msg = str(e)
            
            log.error(f"http error: {msg}")
            raise BinanceAPIError(msg)
        except requests.exceptions.RequestException as e:
            log.error(f"network error: {e}")
            raise NetworkError(f"connection failed: {e}")

    def get_server_time(self) -> int:
        """grabs the server time to sync requests"""
        res = self._request("GET", "/fapi/v1/time")
        return res["serverTime"]

    def get_exchange_info(self, symbol: str = None) -> dict:
        """fetches symbol metadata"""
        res = self._request("GET", "/fapi/v1/exchangeInfo")
        if not symbol:
            return res
            
        for s in res.get("symbols", []):
            if s["symbol"] == symbol.upper():
                return s
                
        raise BinanceAPIError(f"symbol {symbol} not found")

    def place_order(self, **params) -> dict:
        """posts an order to binance"""
        return self._request("POST", "/fapi/v1/order", params=params, signed=True)
