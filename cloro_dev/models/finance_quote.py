from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_stat import KeyStat, KeyStatDict


class FinanceQuote(SdkBaseModel):
    """The quote of Google's market summary, on queries for a stock, a fund, an index, a future or a crypto currency
    (e.g. "aapl stock", "bitcoin price"). Values are text as Google shows them, in the language of the SERP, and the
    field is omitted from ``result`` when the SERP has no market summary."""

    name: Optional[str] = UNSET
    """Name of the instrument as shown (e.g. "Apple Inc", "DAX Performance Index", "Bitcoin")"""

    symbol: Optional[str] = UNSET
    """Ticker symbol (e.g. "AAPL", "DAX", "BTC")"""

    exchange: Optional[str] = UNSET
    """Exchange of the ticker, as Google Finance names it (e.g. "NASDAQ", "INDEXDB"). Absent on a crypto quote"""

    price: str
    """Price as shown (e.g. "348.22", "26.544,21")"""

    currency: Optional[str] = UNSET
    """Currency of the price (e.g. "USD", "EUR", "GBX"). Absent on an index"""

    change: Optional[str] = UNSET
    """Change today as shown, with its sign (e.g. "+4.23", "−121,83")"""

    change_percent: Optional[str] = Field(default=UNSET, alias="changePercent")
    """Change today in percent as shown, without a sign (e.g. "1.23%", "0,75 %"). The sign is in ``change``"""

    timestamp: Optional[str] = UNSET
    """Date and time Google shows under the price. When the market is closed, this is the time of Google's latest
    after-hours or pre-market quote, so it can be later than the close that ``price`` shows"""

    key_stats: Optional[list[KeyStat]] = Field(default=UNSET, alias="keyStats")
    """The key stats under the chart, in page order. The stats depend on the instrument: a stock has its market cap, P/E
    ratio and dividend, an index its previous close, a future its volume and open interest. On mobile, a stock or a fund
    has its 52-week high and low as one range (e.g. "243.42 - 355.91"). A crypto quote has no key stats."""


class FinanceQuoteDict(TypedDict):
    name: NotRequired[str]
    symbol: NotRequired[str]
    exchange: NotRequired[str]
    price: str
    currency: NotRequired[str]
    change: NotRequired[str]
    change_percent: NotRequired[str]
    timestamp: NotRequired[str]
    key_stats: NotRequired[list[KeyStatDict]]
