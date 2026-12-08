from typing import TypedDict


class QuoteDict(TypedDict, total=False):

    high: list[float]
    volume: list[float]
    open: list[float]
    close: list[float]
    low: list[float]


class AdjCloseDict(TypedDict, total=False):

    adjclose: list[float]


class IndicatorsDict(TypedDict):

    quote: list[QuoteDict]
    adjclose: list[AdjCloseDict]


class TradingPeriodDict(TypedDict):

    timezone: str
    start: int
    end: int
    gmtoffset: int


class CurrentTradingPeriodDict(TypedDict):

    pre: TradingPeriodDict
    regular: TradingPeriodDict
    post: TradingPeriodDict


class ChartMetaDictBase(TypedDict):

    currency: str
    symbol: str
    exchangeName: str
    instrumentType: str
    firstTradeDate: int
    regularMarketTime: int
    gmtoffset: int
    timezone: str
    exchangeTimezoneName: str
    regularMarketPrice: float
    chartPreviousClose: float
    priceHint: int
    dataGranularity: str
    range: str | None
    scale: int | None
    previousClose: float | None


class ChartMetaDict(ChartMetaDictBase, total=False):

    currentTradingPeriod: CurrentTradingPeriodDict
    fullExchangeName: str
    validRanges: list[str]
    tradingPeriods: list[list[TradingPeriodDict]]


class ChartDataRecord(ChartMetaDictBase):

    timestamp: int
    high: float
    low: float
    volume: float
    open: float
    close: float
    adjclose: float
