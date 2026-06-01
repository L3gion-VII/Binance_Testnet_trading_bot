import hmac
import hashlib
import time
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = "https://testnet.binancefuture.com"


class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env file")

        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        })

    def _sign(self, params: dict) -> dict:
        """Add timestamp and HMAC SHA256 signature to params."""
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def post(self, endpoint: str, params: dict) -> dict:
        """Sign and send a POST request to Binance Futures Testnet."""
        signed_params = self._sign(params)
        url = f"{BASE_URL}{endpoint}"

        try:
            response = self.session.post(url, data=signed_params, timeout=10)
            response.raise_for_status()
            return response.json()

        except requests.exceptions.ConnectionError:
            raise ConnectionError("Unable to reach Binance Testnet. Check your internet connection.")

        except requests.exceptions.Timeout:
            raise TimeoutError("Request to Binance Testnet timed out. Try again.")

        except requests.exceptions.HTTPError as e:
            error_data = {}
            try:
                error_data = response.json()
            except Exception:
                pass
            code = error_data.get("code", "unknown")
            msg = error_data.get("msg", str(e))
            raise RuntimeError(f"Binance API error {code}: {msg}")

    def get(self, endpoint: str, params: dict = None) -> dict:
        """Sign and send a GET request to Binance Futures Testnet."""
        if params is None:
            params = {}
        signed_params = self._sign(params.copy())
        url = f"{BASE_URL}{endpoint}"

        try:
            response = self.session.get(url, params=signed_params, timeout=10)
            response.raise_for_status()
            return response.json()

        except requests.exceptions.ConnectionError:
            raise ConnectionError("Unable to reach Binance Testnet. Check your internet connection.")

        except requests.exceptions.Timeout:
            raise TimeoutError("Request to Binance Testnet timed out. Try again.")

        except requests.exceptions.HTTPError as e:
            error_data = {}
            try:
                error_data = response.json()
            except Exception:
                pass
            code = error_data.get("code", "unknown")
            msg = error_data.get("msg", str(e))
            raise RuntimeError(f"Binance API error {code}: {msg}")