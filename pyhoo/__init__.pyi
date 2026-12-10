import asyncio as asyncio
import datetime as _datetime
from collections.abc import Iterable as Iterable
from typing import Any as Any
from typing import Literal as _Literal
from typing import NotRequired as _NotRequired
from typing import TypeAlias as _TypeAlias
from typing import TypedDict as _TypedDict
from typing import Unpack as _Unpack
from typing import cast as cast
from typing import overload as _overload

import pandas as _pandas

from pyhoo.config import endpoints_config as endpoints_config
from pyhoo.errors import ApiError as ApiError
from pyhoo.parsers.abc import BaseParser as BaseParser
from pyhoo.requester import Requester as Requester
from pyhoo.types import ApiResponse as ApiResponse
from pyhoo.types import Endpoint as Endpoint
from pyhoo.types import ErrorDescription as ErrorDescription

pd: Any

_Granularity: _TypeAlias = _Literal[
    "1m",
    "2m",
    "5m",
    "15m",
    "30m",
    "1h",
    "1d",
    "5d",
    "1w",
    "1mo",
    "3mo",
]
_Range: _TypeAlias = _Literal[
    "1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max"
]

class _ChartParams(_TypedDict):
    start: _datetime.datetime
    end: _datetime.datetime
    granularity: _NotRequired[_Granularity]
    range: _NotRequired[_Range]

class _FundamentalsParams(_TypedDict, total=False):
    start: _datetime.datetime
    end: _datetime.datetime
    type: list[str]

class _OptionsParams(_TypedDict, total=False):
    start: _datetime.datetime
    end: _datetime.datetime
    strikeMin: float
    strikeMax: float

@_overload
def get(
    endpoint: _Literal["chart"],
    tickers: str | Iterable[str],
    max_concurrent_calls: int = 1,
    ignore_errors: bool = False,
    **params: _Unpack[_ChartParams],
) -> _pandas.DataFrame: ...
@_overload
def get(
    endpoint: _Literal["fundamentals"],
    tickers: str | Iterable[str],
    max_concurrent_calls: int = 1,
    ignore_errors: bool = False,
    **params: _Unpack[_FundamentalsParams],
) -> _pandas.DataFrame: ...
@_overload
def get(
    endpoint: _Literal["options"],
    tickers: str | Iterable[str],
    max_concurrent_calls: int = 1,
    ignore_errors: bool = False,
    **params: _Unpack[_OptionsParams],
) -> _pandas.DataFrame: ...
