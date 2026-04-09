# zhuhana/zhuhana.py

import requests
from .types import OHLCData, OHLCResponse, OHLCListResponse

class ZhuhanaClass:
    """
    SDK client for interacting with the Zhuhana API.
    Provides methods for fetching OHLC (Open-High-Low-Close) market data
    for both single "next" steps and paginated ranges.
    """

    def __init__(self, api_endpoint: str, token: str):
        """
        Initialize the Zhuhana SDK client.

        Args:
            api_endpoint (str): Base URL of the Zhuhana API.
            token (str): User algorithm token for authentication, passed as `USER_ALGORITHM_TOKEN` header.
        """
        self.api_endpoint = api_endpoint
        self.token = token

    def get_ohlc_data_with_next(self, current_time: str, end_time: str, symbol: str, market: str, next_step: int) -> OHLCResponse:
        """
        Fetch OHLC data for a single step in a backtest, starting from a given time.
        The API also returns a `next_url` for fetching subsequent data.

        Args:
            current_time (str): Start time for the OHLC data (ISO 8601 format).
            end_time (str): End time for the OHLC data (ISO 8601 format).
            symbol (str): Ticker symbol (e.g., "SPY").
            market (str): Market the symbol belongs to (e.g., "NYSEARCA").
            next_step (int): Time step in seconds to advance between data points (e.g., 86400 for daily data).

        Returns:
            OHLCResponse: Contains the status, description, single OHLC data point, and `next_url` if available.

        Raises:
            Exception: If the request fails or the API returns a non-success status.
        """
        url = self.api_endpoint + "/v1/backtest/ohlc/next/"
        params = {
            "current_time": current_time,
            "end_time": end_time,
            "symbol": symbol,
            "market": market,
            "next_step": next_step
        }
        headers = {
            "USER_ALGORITHM_TOKEN": self.token
        }

        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        if response.status_code != 200 or data.get("status") != 1:
            raise Exception(f"Failed to fetch data: {data}")

        ohlc_raw = data["ohlc_data"]
        ohlc = OHLCData(**ohlc_raw)

        return OHLCResponse(
            status=data["status"],
            status_description=data["status_description"],
            ohlc_data=ohlc,
            next_url=data.get("next_url")
        )

    def get_ohlc_data_range(
        self,
        start_time: str,
        end_time: str,
        symbol: str,
        market: str,
        page_no: int,
        page_limit: int
    ) -> OHLCListResponse:
        """
        Fetch a range of OHLC data points for a given symbol and market.
        The API supports pagination via `page_no` and `page_limit`.

        Args:
            start_time (str): Start time for the OHLC data (ISO 8601 format).
            end_time (str): End time for the OHLC data (ISO 8601 format).
            symbol (str): Ticker symbol (e.g., "SPY").
            market (str): Market the symbol belongs to (e.g., "NYSEARCA").
            page_no (int): Page number to fetch (starting from 1).
            page_limit (int): Number of records to fetch per page.

        Returns:
            OHLCListResponse: Contains the status, description, and a list of OHLC data points.

        Raises:
            Exception: If the request fails or the API returns a non-success status.
        """

        url = self.api_endpoint + "/v1/backtest/ohlc/range/"
        params = {
            "start_time": start_time,
            "end_time": end_time,
            "symbol": symbol,
            "market": market,
            "page_no": page_no,
            "page_limit": page_limit
        }
        headers = {
            "USER_ALGORITHM_TOKEN": self.token
        }

        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        if response.status_code != 200 or data.get("status") != 1:
            raise Exception(f"Failed to fetch data: {data}")

        ohlc_list = [OHLCData(**item) for item in data["OHLCData"]]

        return OHLCListResponse(
            status=data["status"],
            status_description=data["statusDescription"],
            ohlc_data=ohlc_list
        )
