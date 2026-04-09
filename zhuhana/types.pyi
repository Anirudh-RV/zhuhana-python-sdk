from dataclasses import dataclass
from typing import Optional, List
from enum import Enum

class OrderSide(str, Enum):
    BUY: str
    SELL: str
    SHORT: str
    INVALID: str

class OrderType(str, Enum):
    MARKET: str
    LIMIT: str
    STOP: str
    STOP_LIMIT: str
    FILL_OR_KILL: str
    IMMEDIATE_OR_CANCEL: str
    ALL_OR_NONE: str
    INVALID: str

class OrderMode(str, Enum):
    INTRADAY: str
    DELIVERY: str

class OrderDomain(str, Enum):
    BACKTEST: str

class OrderTIF(str, Enum):
    DAY: str
    GTC: str
    IOC: str

@dataclass
class OrderInstruction:
    side: OrderSide
    type: OrderType
    mode: OrderMode
    tif: OrderTIF
    domain: OrderDomain
    quantity: float
    price: Optional[float] = ...

@dataclass
class OHLCData:
    Symbol: str
    Market: str
    Date_Time: str
    Open: float
    High: float
    Low: float
    Close: float
    Volume: int
    Day: int
    Weekday: int
    Week: int
    Month: int
    Year: int

@dataclass
class OHLCResponse:
    status: int
    status_description: str
    ohlc_data: OHLCData
    next_url: Optional[str]

@dataclass
class OHLCListResponse:
    status: int
    status_description: str
    ohlc_data: List[OHLCData]
