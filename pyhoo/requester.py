import asyncio
from collections.abc import Iterable
from typing import Any, cast

import aiohttp

from pyhoo.getter import GetTickerDataTask
from pyhoo.types import ApiResponse

_DEFAULT_HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "User-Agent": "Mozilla/5.0",
}


class Requester:

    _path: str
    _tickers: Iterable[str]
    _max_concurrent_calls: int
    _params: dict[str, Any]

    def __init__(
        self,
        path: str,
        tickers: Iterable[str],
        max_concurrent_calls: int = 100,
        **params: Any,
    ) -> None:
        self._path = path
        self._tickers = tickers
        self._params = params
        self._max_concurrent_calls = max_concurrent_calls

    async def request(self) -> list[dict[str, ApiResponse]]:
        """Asynchronously fire requests by ticker thanks to the `GetTickerDataTask`."""
        connector = aiohttp.TCPConnector(limit=self._max_concurrent_calls)
        async with aiohttp.ClientSession(
            connector=connector,
            headers=_DEFAULT_HEADERS,
        ) as session:
            tasks = []
            for ticker in self._tickers:
                tasks.append(
                    GetTickerDataTask(
                        path=self._path,
                        ticker=ticker,
                        **self._params,
                    ).run(session=session)
                )
            responses = cast(
                list[dict[str, ApiResponse]],
                await asyncio.gather(*tasks, return_exceptions=False),
            )
            return responses
