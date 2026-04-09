from .types import OHLCResponse

class ZhuhanaClass:
    api_endpoint: str
    token: str

    def __init__(self, api_endpoint: str, token: str) -> None: ...

    def get_ohlc_data_with_next(
        self,
        current_time: str,
        end_time: str,
        symbol: str,
        market: str,
        next_step: int
    ) -> OHLCResponse: ...
