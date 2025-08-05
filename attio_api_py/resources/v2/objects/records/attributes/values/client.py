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
        object: str,
        record_id: str,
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
    ) -> models.V2ObjectsRecordsAttributesValuesListResponse:
        """
        List record attribute values

        Gets all values for a given attribute on a record. Historic values can be queried using the `show_historic` query param. Historic values cannot be queried on COMINT (Communication Intelligence) or enriched attributes and the endpoint will return a 400 error if this is attempted. Historic values are sorted from oldest to newest (by `active_from`). Some attributes are subject to billing status and will return an empty array of values if theworkspace being queried does not have the required billing flag enabled.

        Required scopes: `record_permission:read`, `object_configuration:read`.

        GET /v2/objects/{object}/records/{record_id}/attributes/{attribute}/values

        Args:
            limit: The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination).
            show_historic: If `true`, the endpoint will return all historic values for the attribute. If `false`, the endpoint will only return the currently active value(s). Defaults to `false`. Cannot be set to `true` for COMINT attributes or enriched attributes on people/company objects.
            attribute: A UUID or slug to identify the attribute you want to query values on.
            object: A UUID or slug to identify the object the record belongs to.
            record_id: A UUID to identify the record you want to query values on.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.attributes.values.list(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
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
            path=f"/v2/objects/{object}/records/{record_id}/attributes/{attribute}/values",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ObjectsRecordsAttributesValuesListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncValuesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        attribute: str,
        object: str,
        record_id: str,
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
    ) -> models.V2ObjectsRecordsAttributesValuesListResponse:
        """
        List record attribute values

        Gets all values for a given attribute on a record. Historic values can be queried using the `show_historic` query param. Historic values cannot be queried on COMINT (Communication Intelligence) or enriched attributes and the endpoint will return a 400 error if this is attempted. Historic values are sorted from oldest to newest (by `active_from`). Some attributes are subject to billing status and will return an empty array of values if theworkspace being queried does not have the required billing flag enabled.

        Required scopes: `record_permission:read`, `object_configuration:read`.

        GET /v2/objects/{object}/records/{record_id}/attributes/{attribute}/values

        Args:
            limit: The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination).
            show_historic: If `true`, the endpoint will return all historic values for the attribute. If `false`, the endpoint will only return the currently active value(s). Defaults to `false`. Cannot be set to `true` for COMINT attributes or enriched attributes on people/company objects.
            attribute: A UUID or slug to identify the attribute you want to query values on.
            object: A UUID or slug to identify the object the record belongs to.
            record_id: A UUID to identify the record you want to query values on.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.attributes.values.list(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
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
            path=f"/v2/objects/{object}/records/{record_id}/attributes/{attribute}/values",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2ObjectsRecordsAttributesValuesListResponse,
            request_options=request_options or default_request_options(),
        )
