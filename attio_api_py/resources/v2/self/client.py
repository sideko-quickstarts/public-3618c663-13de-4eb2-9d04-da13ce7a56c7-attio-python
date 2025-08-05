import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)
from attio_api_py.types import models


class SelfClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Union[models.V2SelfListResponseObj0, models.V2SelfListResponseObj1]:
        """
        Identify

        Identify the current access token, the workspace it is linked to, and any permissions it has.

        GET /v2/self

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.self.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v2/self",
            auth_names=["oauth2"],
            cast_to=typing.Union[
                models.V2SelfListResponseObj0, models.V2SelfListResponseObj1
            ],
            request_options=request_options or default_request_options(),
        )


class AsyncSelfClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Union[models.V2SelfListResponseObj0, models.V2SelfListResponseObj1]:
        """
        Identify

        Identify the current access token, the workspace it is linked to, and any permissions it has.

        GET /v2/self

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.self.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v2/self",
            auth_names=["oauth2"],
            cast_to=typing.Union[
                models.V2SelfListResponseObj0, models.V2SelfListResponseObj1
            ],
            request_options=request_options or default_request_options(),
        )
