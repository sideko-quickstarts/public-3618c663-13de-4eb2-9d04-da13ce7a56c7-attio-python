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


class OptionsClient:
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
    ) -> models.V2AttributesOptionsListResponse:
        """
        List select options

        Lists all select options for a particular attribute on either an object or a list.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes/{attribute}/options

        Args:
            show_archived: `true` if you want the results to include archived select options.
            attribute: A UUID or slug to identify the attribute you want to list select options on.
            identifier: A UUID or slug to identify the object or list the select attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.options.list(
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
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/options",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2AttributesOptionsListResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        attribute: str,
        data: params.V2AttributesOptionsPatchBodyData,
        identifier: str,
        option: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesOptionsPatchResponse:
        """
        Update a select option

        Updates a select option on an attribute on either an object or a list.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/{target}/{identifier}/attributes/{attribute}/options/{option}

        Args:
            attribute: A UUID or slug to identify the select attribute.
            data: V2AttributesOptionsPatchBodyData
            identifier: A UUID or slug to identify the object or list the select attribute belongs to.
            option: A UUID or select option title to identify the select option you would like to update.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.options.patch(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={"is_archived": False, "title": "Medium"},
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            option="Medium",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesOptionsPatchBody,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/options/{option}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesOptionsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        attribute: str,
        data: params.V2AttributesOptionsCreateBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesOptionsCreateResponse:
        """
        Create a select option

        Adds a select option to a select attribute on an object or a list.

        Required scopes: `object_configuration:read-write`.

        POST /v2/{target}/{identifier}/attributes/{attribute}/options

        Args:
            attribute: A UUID or slug to identify the attribute to create a select option on.
            data: V2AttributesOptionsCreateBodyData
            identifier: A UUID or slug to identify the object or list the select attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.options.create(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={"title": "Medium"},
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesOptionsCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/options",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesOptionsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncOptionsClient:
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
    ) -> models.V2AttributesOptionsListResponse:
        """
        List select options

        Lists all select options for a particular attribute on either an object or a list.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes/{attribute}/options

        Args:
            show_archived: `true` if you want the results to include archived select options.
            attribute: A UUID or slug to identify the attribute you want to list select options on.
            identifier: A UUID or slug to identify the object or list the select attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.options.list(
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
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/options",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2AttributesOptionsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        attribute: str,
        data: params.V2AttributesOptionsPatchBodyData,
        identifier: str,
        option: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesOptionsPatchResponse:
        """
        Update a select option

        Updates a select option on an attribute on either an object or a list.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/{target}/{identifier}/attributes/{attribute}/options/{option}

        Args:
            attribute: A UUID or slug to identify the select attribute.
            data: V2AttributesOptionsPatchBodyData
            identifier: A UUID or slug to identify the object or list the select attribute belongs to.
            option: A UUID or select option title to identify the select option you would like to update.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.options.patch(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={"is_archived": False, "title": "Medium"},
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            option="Medium",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesOptionsPatchBody,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/options/{option}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesOptionsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        attribute: str,
        data: params.V2AttributesOptionsCreateBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesOptionsCreateResponse:
        """
        Create a select option

        Adds a select option to a select attribute on an object or a list.

        Required scopes: `object_configuration:read-write`.

        POST /v2/{target}/{identifier}/attributes/{attribute}/options

        Args:
            attribute: A UUID or slug to identify the attribute to create a select option on.
            data: V2AttributesOptionsCreateBodyData
            identifier: A UUID or slug to identify the object or list the select attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.options.create(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={"title": "Medium"},
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data},
            dump_with=params._SerializerV2AttributesOptionsCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}/options",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesOptionsCreateResponse,
            request_options=request_options or default_request_options(),
        )
