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


class ValuesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        attribute: str,
        entry_id: str,
        list_: str,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        show_historic: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesAttributesValuesListResponse:
        """
        List attribute values for a list entry

        Gets all values for a given attribute on a list entry. This endpoint has the ability to return all historic values using the `show_historic` query param. Historic values are sorted from oldest to newest (by `active_from`).

        Required scopes: `list_entry:read`, `list_configuration:read`.

        GET /v2/lists/{list}/entries/{entry_id}/attributes/{attribute}/values

        Args:
            limit: The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination).
            show_historic: If `true`, the endpoint will return all historic values for the attribute. If `false`, the endpoint will only return the currently active value(s). Defaults to `false`. Can only be set to `true` for attributes which support historic data; the endpoint will throw if set to `true` for non-historic attributes.
            attribute: A UUID or slug to identify the attribute you want to query values on.
            entry_id: A UUID identifying the entry.
            list: A UUID or slug identifying the list the entry is in.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.attributes.values.list(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="enterprise_sales",
            limit=10,
            offset=5,
            show_historic=True,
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
        if not isinstance(show_historic, type_utils.NotGiven):
            encode_query_param(
                _query,
                "show_historic",
                to_encodable(item=show_historic, dump_with=bool),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path=f"/v2/lists/{list_}/entries/{entry_id}/attributes/{attribute}/values",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ListsEntriesAttributesValuesListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncValuesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        attribute: str,
        entry_id: str,
        list_: str,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        show_historic: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesAttributesValuesListResponse:
        """
        List attribute values for a list entry

        Gets all values for a given attribute on a list entry. This endpoint has the ability to return all historic values using the `show_historic` query param. Historic values are sorted from oldest to newest (by `active_from`).

        Required scopes: `list_entry:read`, `list_configuration:read`.

        GET /v2/lists/{list}/entries/{entry_id}/attributes/{attribute}/values

        Args:
            limit: The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination).
            show_historic: If `true`, the endpoint will return all historic values for the attribute. If `false`, the endpoint will only return the currently active value(s). Defaults to `false`. Can only be set to `true` for attributes which support historic data; the endpoint will throw if set to `true` for non-historic attributes.
            attribute: A UUID or slug to identify the attribute you want to query values on.
            entry_id: A UUID identifying the entry.
            list: A UUID or slug identifying the list the entry is in.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.attributes.values.list(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="enterprise_sales",
            limit=10,
            offset=5,
            show_historic=True,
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
        if not isinstance(show_historic, type_utils.NotGiven):
            encode_query_param(
                _query,
                "show_historic",
                to_encodable(item=show_historic, dump_with=bool),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path=f"/v2/lists/{list_}/entries/{entry_id}/attributes/{attribute}/values",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ListsEntriesAttributesValuesListResponse,
            request_options=request_options or default_request_options(),
        )
