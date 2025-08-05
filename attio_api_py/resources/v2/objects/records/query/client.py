import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)
from attio_api_py.types import models, params


class QueryClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        object: str,
        filter: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sorts: typing.Union[
            typing.Optional[
                typing.List[
                    typing.Union[
                        params.V2ObjectsRecordsQueryCreateBodySortsItemObj0,
                        params.V2ObjectsRecordsQueryCreateBodySortsItemObj1,
                    ]
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsQueryCreateResponse:
        """
        List records

        Lists people, company or other records, with the option to filter and sort results.

        Required scopes: `record_permission:read`, `object_configuration:read`.

        POST /v2/objects/{object}/records/query

        Args:
            filter: An object used to filter results to a subset of results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting).
            limit: The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
            sorts: An object used to sort results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting).
            object: A UUID or slug to identify the object to list records for.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.query.create(
            object="people",
            filter={"name": "Ada Lovelace"},
            limit=500.0,
            offset=0.0,
            sorts=[{"attribute": "string", "direction": "asc"}],
        )
        ```
        """
        _json = to_encodable(
            item={"filter": filter, "limit": limit, "offset": offset, "sorts": sorts},
            dump_with=params._SerializerV2ObjectsRecordsQueryCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v2/objects/{object}/records/query",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsQueryCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncQueryClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        object: str,
        filter: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sorts: typing.Union[
            typing.Optional[
                typing.List[
                    typing.Union[
                        params.V2ObjectsRecordsQueryCreateBodySortsItemObj0,
                        params.V2ObjectsRecordsQueryCreateBodySortsItemObj1,
                    ]
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsQueryCreateResponse:
        """
        List records

        Lists people, company or other records, with the option to filter and sort results.

        Required scopes: `record_permission:read`, `object_configuration:read`.

        POST /v2/objects/{object}/records/query

        Args:
            filter: An object used to filter results to a subset of results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting).
            limit: The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
            sorts: An object used to sort results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting).
            object: A UUID or slug to identify the object to list records for.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.query.create(
            object="people",
            filter={"name": "Ada Lovelace"},
            limit=500.0,
            offset=0.0,
            sorts=[{"attribute": "string", "direction": "asc"}],
        )
        ```
        """
        _json = to_encodable(
            item={"filter": filter, "limit": limit, "offset": offset, "sorts": sorts},
            dump_with=params._SerializerV2ObjectsRecordsQueryCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v2/objects/{object}/records/query",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsQueryCreateResponse,
            request_options=request_options or default_request_options(),
        )
