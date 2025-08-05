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
from attio_api_py.resources.v2.attributes.options import (
    AsyncOptionsClient,
    OptionsClient,
)
from attio_api_py.resources.v2.attributes.statuses import (
    AsyncStatusesClient,
    StatusesClient,
)
from attio_api_py.types import models, params


class AttributesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.options = OptionsClient(base_client=self._base_client)
        self.statuses = StatusesClient(base_client=self._base_client)

    def list(
        self,
        *,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        show_archived: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesListResponse:
        """
        List attributes

        Lists all attributes defined on a specific object or list. Attributes are returned in the order that they are sorted by in the UI.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes

        Args:
            limit: The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination).
            show_archived: Whether archived attributes should be included in the results. See the [full guide to archiving here](/docs/archiving-vs-deleting).
            identifier: A UUID or slug to identify the object or list the attributes belong to.
            target: Whether the attributes are on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.list(
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
            limit=10,
            offset=5,
            show_archived=True,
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
            path=f"/v2/{target}/{identifier}/attributes",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2AttributesListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        attribute: str,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesGetResponse:
        """
        Get an attribute

        Gets information about a single attribute on either an object or a list.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes/{attribute}

        Args:
            attribute: A UUID or slug to identify the attribute.
            identifier: A UUID or slug to identify the object or list the attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.get(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}",
            auth_names=["oauth2"],
            cast_to=models.V2AttributesGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        attribute: str,
        data: params.V2AttributesPatchBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesPatchResponse:
        """
        Update an attribute

        Updates a single attribute on a given object or list.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/{target}/{identifier}/attributes/{attribute}

        Args:
            attribute: A UUID or slug to identify the attribute.
            data: V2AttributesPatchBodyData
            identifier: A UUID or slug to identify the object or list the attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.patch(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={
                "api_slug": "my-attribute",
                "default_value": {"template": "current-user", "type_": "dynamic"},
                "description": "Lorem ipsum",
                "is_archived": False,
                "is_required": True,
                "is_unique": True,
                "title": "Your Attribute",
            },
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2AttributesPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2AttributesCreateBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesCreateResponse:
        """
        Create an attribute

        Creates a new attribute on either an object or a list.

        To create an attribute on an object, you must also have the `object_configuration:read-write` scope.

        To create an attribute on a list, you must also have the `list_configuration:read-write` scope.

        POST /v2/{target}/{identifier}/attributes

        Args:
            data: V2AttributesCreateBodyData
            identifier: A UUID or slug to identify the object or list the attribute belongs to.
            target: Whether the attribute is to be created on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.attributes.create(
            data={
                "api_slug": "my-attribute",
                "config": {},
                "default_value": {"template": "current-user", "type_": "dynamic"},
                "description": "Lorem ipsum",
                "is_multiselect": True,
                "is_required": True,
                "is_unique": True,
                "title": "Your Attribute",
                "type_": "text",
            },
            identifier="97052eb9-e65e-443f-a297-f2d9a4a7f795",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2AttributesCreateBody
        )
        return self._base_client.request(
            method="POST",
            path=f"/v2/{target}/{identifier}/attributes",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncAttributesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.options = AsyncOptionsClient(base_client=self._base_client)
        self.statuses = AsyncStatusesClient(base_client=self._base_client)

    async def list(
        self,
        *,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        show_archived: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesListResponse:
        """
        List attributes

        Lists all attributes defined on a specific object or list. Attributes are returned in the order that they are sorted by in the UI.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes

        Args:
            limit: The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination).
            show_archived: Whether archived attributes should be included in the results. See the [full guide to archiving here](/docs/archiving-vs-deleting).
            identifier: A UUID or slug to identify the object or list the attributes belong to.
            target: Whether the attributes are on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.list(
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
            limit=10,
            offset=5,
            show_archived=True,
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
            path=f"/v2/{target}/{identifier}/attributes",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2AttributesListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        attribute: str,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesGetResponse:
        """
        Get an attribute

        Gets information about a single attribute on either an object or a list.

        Required scopes: `object_configuration:read`.

        GET /v2/{target}/{identifier}/attributes/{attribute}

        Args:
            attribute: A UUID or slug to identify the attribute.
            identifier: A UUID or slug to identify the object or list the attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.get(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}",
            auth_names=["oauth2"],
            cast_to=models.V2AttributesGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        attribute: str,
        data: params.V2AttributesPatchBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesPatchResponse:
        """
        Update an attribute

        Updates a single attribute on a given object or list.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/{target}/{identifier}/attributes/{attribute}

        Args:
            attribute: A UUID or slug to identify the attribute.
            data: V2AttributesPatchBodyData
            identifier: A UUID or slug to identify the object or list the attribute belongs to.
            target: Whether the attribute is on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.patch(
            attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            data={
                "api_slug": "my-attribute",
                "default_value": {"template": "current-user", "type_": "dynamic"},
                "description": "Lorem ipsum",
                "is_archived": False,
                "is_required": True,
                "is_unique": True,
                "title": "Your Attribute",
            },
            identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2AttributesPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/{target}/{identifier}/attributes/{attribute}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2AttributesCreateBodyData,
        identifier: str,
        target: typing_extensions.Literal["lists", "objects"],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2AttributesCreateResponse:
        """
        Create an attribute

        Creates a new attribute on either an object or a list.

        To create an attribute on an object, you must also have the `object_configuration:read-write` scope.

        To create an attribute on a list, you must also have the `list_configuration:read-write` scope.

        POST /v2/{target}/{identifier}/attributes

        Args:
            data: V2AttributesCreateBodyData
            identifier: A UUID or slug to identify the object or list the attribute belongs to.
            target: Whether the attribute is to be created on an object or a list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.attributes.create(
            data={
                "api_slug": "my-attribute",
                "config": {},
                "default_value": {"template": "current-user", "type_": "dynamic"},
                "description": "Lorem ipsum",
                "is_multiselect": True,
                "is_required": True,
                "is_unique": True,
                "title": "Your Attribute",
                "type_": "text",
            },
            identifier="97052eb9-e65e-443f-a297-f2d9a4a7f795",
            target="lists",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2AttributesCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v2/{target}/{identifier}/attributes",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2AttributesCreateResponse,
            request_options=request_options or default_request_options(),
        )
