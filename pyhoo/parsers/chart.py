from itertools import zip_longest
from typing import cast

from pyhoo.models.chart import ChartMeta, Indicators
from pyhoo.models.iterables import Timestamp
from pyhoo.parsers.abc import BaseParser
from pyhoo.types.chart import ChartDataRecord, ChartMetaDict, IndicatorsDict


class ChartParser(BaseParser):

    meta: ChartMeta
    timestamp: Timestamp
    indicators: Indicators

    def __init__(
        self,
        meta: ChartMetaDict,
        indicators: IndicatorsDict,
        timestamp: list[int] | None = None,
    ) -> None:
        self.meta = ChartMeta(**meta)
        self.timestamp = Timestamp(timestamp or [])
        self.indicators = Indicators(indicators)

    def to_records(self) -> list[ChartDataRecord]:
        if len(self.timestamp) == 0:
            return []

        return [
            cast(
                ChartDataRecord,
                {
                    "timestamp": timestamp,
                    "high": high,
                    "low": low,
                    "volume": volume,
                    "open": open,
                    "close": close,
                    "adjclose": adjclose,
                    **self.meta.to_dict(),
                },
            )
            for timestamp, high, low, volume, open, close, adjclose in zip_longest(
                self.timestamp,
                self.indicators.quote.high,
                self.indicators.quote.low,
                self.indicators.quote.volume,
                self.indicators.quote.open,
                self.indicators.quote.close,
                self.indicators.adjclose.adjclose,
            )
        ]
