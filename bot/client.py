import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode

from .logging_config import setup_logger

API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"

BASE_URL = "https://testnet.binancefuture.com"

logger = setup_logger("binance_client", "client.log")


class BinanceFuturesClient:
    def __init__(self, api_key=API_KEY, api_secret=API_SECRET):
        self.api_key = api_key
        self.api_secret = api_secret

    def _sign_payload(self, params: dict) -> dict:
        """Add signature to the request."""
        query = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        params["signature"] = signature
        return params

    def _headers(self):
        return {
            "X-MBX-APIKEY": self.api_key
        }

    def _send_request(self, method: str, endpoint: str, params=None):
        """Generic REST API wrapper with logging & error handling."""
        url = BASE_URL + endpoint
        params = params or {}

        try:
            logger.info(f"REQUEST: {method} {url} - params={params}")

            if method == "GET":
                r = requests.get(url, params=params, headers=self._headers(), timeout=5)
            elif method == "POST":
                r = requests.post(url, params=params, headers=self._headers(), timeout=5)
            else:
                raise ValueError("Unsupported HTTP method")

            logger.info(f"RESPONSE: {r.status_code} - {r.text}")

            r.raise_for_status()
            return r.json()

        except requests.exceptions.RequestException as e:
            logger.error(f"NETWORK/API ERROR: {e}")
            raise RuntimeError(f"API request failed: {e}")

    # ------------------------
    #   ORDER ENDPOINT
    # ------------------------
    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        signed_params = self._sign_payload(params)

        return self._send_request("POST", endpoint, signed_params)
