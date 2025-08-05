import typing
import typing_extensions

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
from attio_api_py.types import models, params


class StatusesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        attribute: str,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        show_archived: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesStatusesListResponse:
        """
        List statuses

        Lists all statuses for a particular status attribute on either an object or a list.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes/{attribute}/statuses

        Args:
            show_archived: `true` if you want the results to include archived statuses. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
            attribute: A UUID or slug to identify the attribute you want to list statuses on.
            identifier: A UUID or slug to identify the object or list the status attribute belongs to.
            target: Whether the attribute is on an object or a list. Please note that the company and people objects do not support status attributes at this time.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.statuses.list(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
            show_archived=True,
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(show_archived, type_utils.NotGiven):
            encode_query_param(
                _query,
                "show_archived",
                to_encodable(item=show_archived, dump_with=bool),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/statuses",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2AttributesStatusesListResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        attribute: str,
        data: params.V2AttributesStatusesPatchBodyData,
        identifier: str,
        status: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesStatusesPatchResponse:
        """
        Update a status

        Update a status on an status attribute on either an object or a list.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/{target}/{identifier}/attributes/{attribute}/statuses/{status}

        Args:
            attribute: A UUID or slug to identify the attribute to update the status on.
            data: V2AttributesStatusesPatchBodyData
            identifier: A UUID or slug to identify the object or list the status attribute belongs to.
            status: A UUID or status title to identify the status to update.
            target: Whether the attribute is on an object or a list. Please note that company and person objects do not support status attributes at this time.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.statuses.patch(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={
                "celebration_enabled": True,
                "is_archived": False,
                "target_time_in_status": "P0Y0M1DT0H0M0S",
                "title": "In Progress",
            },
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            status="In Progress",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesStatusesPatchBody,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/statuses/{status}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesStatusesPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        attribute: str,
        data: params.V2AttributesStatusesCreateBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesStatusesCreateResponse:
        """
        Create a status

        Add a new status to a status attribute on either an object or a list.

        Required scopes: `object_configuration:read-write`.

        POST /v2/{target}/{identifier}/attributes/{attribute}/statuses

        Args:
            attribute: A UUID or slug to identify the attribute the status will belong to.
            data: V2AttributesStatusesCreateBodyData
            identifier: A UUID or slug to identify the object or list the status attribute belongs to.
            target: Whether the attribute is on an object or a list. Please note that company and person objects do not support status attributes at this time.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.statuses.create(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={
                "celebration_enabled": True,
                "target_time_in_status": "P0Y0M1DT0H0M0S",
                "title": "In Progress",
            },
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesStatusesCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/statuses",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesStatusesCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncStatusesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        attribute: str,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        show_archived: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesStatusesListResponse:
        """
        List statuses

        Lists all statuses for a particular status attribute on either an object or a list.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes/{attribute}/statuses

        Args:
            show_archived: `true` if you want the results to include archived statuses. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
            attribute: A UUID or slug to identify the attribute you want to list statuses on.
            identifier: A UUID or slug to identify the object or list the status attribute belongs to.
            target: Whether the attribute is on an object or a list. Please note that the company and people objects do not support status attributes at this time.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.statuses.list(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
            show_archived=True,
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(show_archived, type_utils.NotGiven):
            encode_query_param(
                _query,
                "show_archived",
                to_encodable(item=show_archived, dump_with=bool),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/statuses",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2AttributesStatusesListResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        attribute: str,
        data: params.V2AttributesStatusesPatchBodyData,
        identifier: str,
        status: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesStatusesPatchResponse:
        """
        Update a status

        Update a status on an status attribute on either an object or a list.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/{target}/{identifier}/attributes/{attribute}/statuses/{status}

        Args:
            attribute: A UUID or slug to identify the attribute to update the status on.
            data: V2AttributesStatusesPatchBodyData
            identifier: A UUID or slug to identify the object or list the status attribute belongs to.
            status: A UUID or status title to identify the status to update.
            target: Whether the attribute is on an object or a list. Please note that company and person objects do not support status attributes at this time.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.statuses.patch(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={
                "celebration_enabled": True,
                "is_archived": False,
                "target_time_in_status": "P0Y0M1DT0H0M0S",
                "title": "In Progress",
            },
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            status="In Progress",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesStatusesPatchBody,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/statuses/{status}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesStatusesPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        attribute: str,
        data: params.V2AttributesStatusesCreateBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesStatusesCreateResponse:
        """
        Create a status

        Add a new status to a status attribute on either an object or a list.

        Required scopes: `object_configuration:read-write`.

        POST /v2/{target}/{identifier}/attributes/{attribute}/statuses

        Args:
            attribute: A UUID or slug to identify the attribute the status will belong to.
            data: V2AttributesStatusesCreateBodyData
            identifier: A UUID or slug to identify the object or list the status attribute belongs to.
            target: Whether the attribute is on an object or a list. Please note that company and person objects do not support status attributes at this time.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.statuses.create(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={
                "celebration_enabled": True,
                "target_time_in_status": "P0Y0M1DT0H0M0S",
                "title": "In Progress",
            },
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesStatusesCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/statuses",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesStatusesCreateResponse,
            request_options=request_options or default_request_options(),
        )
