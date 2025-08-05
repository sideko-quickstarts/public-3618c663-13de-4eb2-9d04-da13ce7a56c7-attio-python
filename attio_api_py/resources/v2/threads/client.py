import typing

from attio_api_py.core import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
    type_utils,
)
from attio_api_py.types import models


class ThreadsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        entry_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        list_: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ThreadsListResponse:
        """
        List threads

        List threads of comments on a record or list entry.

        To view threads on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To view threads on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read`.

        GET /v2/threads

        Args:
            entry_id: Use this parameter to filter to threads on a specific entry. Must be passed with `list`.
            limit: The maximum number of results to return. The default is `10` and the maximum is `50`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            list: Use this parameter to filter to threads on a specific entry. Must be passed with `entry_id`. Accepts either a slug or an ID.
            object: Use this parameter to filter to threads on a specific record. Must be passed with `record_id`. Accepts either a slug or an ID.
            offset: The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            record_id: Use this parameter to filter to threads on a specific record. Must be passed with `object`.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.threads.list(
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            limit=10,
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            object="people",
            offset=5,
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(entry_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "entry_id",
                to_encodable(item=entry_id, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(list_, type_utils.NotGiven):
            encode_query_param(
                _query,
                "list",
                to_encodable(item=list_, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "object",
                to_encodable(item=object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(offset, type_utils.NotGiven):
            encode_query_param(
                _query,
                "offset",
                to_encodable(item=offset, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "record_id",
                to_encodable(item=record_id, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/v2/threads",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ThreadsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, thread_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ThreadsGetResponse:
        """
        Get a thread

        Get all comments in a thread.

        To view threads on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To view threads on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read`.

        GET /v2/threads/{thread_id}

        Args:
            thread_id: A UUID which identifies the thread.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.threads.get(thread_id="a649e4d9-435c-43fb-83ba-847b4876f27a")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/threads/{thread_id}",
            auth_names=["oauth2"],
            cast_to=models.V2ThreadsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncThreadsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        entry_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        list_: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ThreadsListResponse:
        """
        List threads

        List threads of comments on a record or list entry.

        To view threads on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To view threads on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read`.

        GET /v2/threads

        Args:
            entry_id: Use this parameter to filter to threads on a specific entry. Must be passed with `list`.
            limit: The maximum number of results to return. The default is `10` and the maximum is `50`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            list: Use this parameter to filter to threads on a specific entry. Must be passed with `entry_id`. Accepts either a slug or an ID.
            object: Use this parameter to filter to threads on a specific record. Must be passed with `record_id`. Accepts either a slug or an ID.
            offset: The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            record_id: Use this parameter to filter to threads on a specific record. Must be passed with `object`.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.threads.list(
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            limit=10,
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            object="people",
            offset=5,
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(entry_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "entry_id",
                to_encodable(item=entry_id, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(list_, type_utils.NotGiven):
            encode_query_param(
                _query,
                "list",
                to_encodable(item=list_, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "object",
                to_encodable(item=object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(offset, type_utils.NotGiven):
            encode_query_param(
                _query,
                "offset",
                to_encodable(item=offset, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "record_id",
                to_encodable(item=record_id, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/v2/threads",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ThreadsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, thread_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ThreadsGetResponse:
        """
        Get a thread

        Get all comments in a thread.

        To view threads on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To view threads on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read`.

        GET /v2/threads/{thread_id}

        Args:
            thread_id: A UUID which identifies the thread.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.threads.get(thread_id="a649e4d9-435c-43fb-83ba-847b4876f27a")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/threads/{thread_id}",
            auth_names=["oauth2"],
            cast_to=models.V2ThreadsGetResponse,
            request_options=request_options or default_request_options(),
        )
