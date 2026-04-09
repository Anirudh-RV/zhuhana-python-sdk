from dataclasses import dataclass
from typing import Optional, List
from enum import Enum

class OrderSide(str, Enum):
    """
    Represents the direction of the trade.
    """
    BUY = "BUY"
    SELL = "SELL"
    SHORT = "SHORT"
    INVALID = "INVALID"


class OrderType(str, Enum):
    """
    Represents the type of order to be executed.
    """
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP = "STOP"
    STOP_LIMIT = "STOP_LIMIT"
    FILL_OR_KILL = "FILL_OR_KILL"
    IMMEDIATE_OR_CANCEL = "IMMEDIATE_OR_CANCEL"
    ALL_OR_NONE = "ALL_OR_NONE"
    INVALID = "INVALID"


class OrderMode(str, Enum):
    """
    Represents the holding duration of the order.
    """
    INTRADAY = "INTRADAY"
    DELIVERY = "DELIVERY"


class OrderDomain(str, Enum):
    """
    Represents the execution context or domain of the order.
    """
    BACKTEST = "BACKTEST"
    PAPER = "PAPER"
    LIVE = "LIVE"


class OrderTIF(str, Enum):
    """
    Time-in-force for the order, defining how long the order remains active.
    """
    DAY = "DAY"
    GTC = "GTC"
    IOC = "IOC"


@dataclass
class OrderInstruction:
    """
    Represents an order to be placed by the strategy.
    """
    side: OrderSide              #: Direction of the order (BUY, SELL, SHORT, etc.)
    type: OrderType              #: Type of order (MARKET, LIMIT, etc.)
    mode: OrderMode              #: Whether INTRADAY or DELIVERY
    tif: OrderTIF                #: Time in force (DAY, IOC, GTC)
    domain: OrderDomain          #: The execution context (e.g., BACKTEST)
    quantity: float              #: Number of units
    price: Optional[float] = None  #: Price (optional for MARKET orders)


@dataclass
class OHLCData:
    """
    Represents a single OHLCV (Open-High-Low-Close-Volume) data point for a symbol.
    """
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
    """
    Response object for an OHLC request that returns a single data point
    along with optional pagination info for the next step.
    """
    status: int
    status_description: str
    ohlc_data: OHLCData
    next_url: Optional[str]

@dataclass
class OHLCListResponse:
    """
    Response object for an OHLC request that returns multiple data points.
    """
    status: int
    status_description: str
    ohlc_data: List[OHLCData]
