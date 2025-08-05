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


class EntriesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        object: str,
        record_id: str,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsEntriesListResponse:
        """
        List record entries

        List all entries, across all lists, for which this record is the parent.

        Required scopes: `record_permission:read`, `object_configuration:read`, `list_entry:read`.

        GET /v2/objects/{object}/records/{record_id}/entries

        Args:
            limit: The maximum number of results to return. The default is `100` and the maximum is `1000`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            object: A UUID or slug identifying the object that the record belongs to.
            record_id: A UUID identifying the record.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.entries.list(
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
            limit=10,
            offset=5,
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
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
        return self._base_client.request(
            method="GET",
            path=f"/v2/objects/{object}/records/{record_id}/entries",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ObjectsRecordsEntriesListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncEntriesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        object: str,
        record_id: str,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsEntriesListResponse:
        """
        List record entries

        List all entries, across all lists, for which this record is the parent.

        Required scopes: `record_permission:read`, `object_configuration:read`, `list_entry:read`.

        GET /v2/objects/{object}/records/{record_id}/entries

        Args:
            limit: The maximum number of results to return. The default is `100` and the maximum is `1000`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            object: A UUID or slug identifying the object that the record belongs to.
            record_id: A UUID identifying the record.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.entries.list(
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
            limit=10,
            offset=5,
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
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
        return await self._base_client.request(
            method="GET",
            path=f"/v2/objects/{object}/records/{record_id}/entries",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ObjectsRecordsEntriesListResponse,
            request_options=request_options or default_request_options(),
        )
