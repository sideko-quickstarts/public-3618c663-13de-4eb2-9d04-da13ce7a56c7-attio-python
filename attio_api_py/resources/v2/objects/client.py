import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
)
from attio_api_py.resources.v2.objects.records import AsyncRecordsClient, RecordsClient
from attio_api_py.types import models, params


class ObjectsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.records = RecordsClient(base_client=self._base_client)

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ObjectsListResponse:
        """
        List objects

        Lists all system-defined and user-defined objects in your workspace.

        Required scopes: `object_configuration:read`.

        GET /v2/objects

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v2/objects",
            auth_names=["oauth2"],
            cast_to=models.V2ObjectsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, object: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ObjectsGetResponse:
        """
        Get an object

        Gets a single object by its `object_id` or slug.

        Required scopes: `object_configuration:read`.

        GET /v2/objects/{object}

        Args:
            object: A UUID or slug to identify the object.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.get(object="people")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/objects/{object}",
            auth_names=["oauth2"],
            cast_to=models.V2ObjectsGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: params.V2ObjectsPatchBodyData,
        object: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsPatchResponse:
        """
        Update an object

        Updates a single object. The object to be updated is identified by its `object_id`.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/objects/{object}

        Args:
            data: V2ObjectsPatchBodyData
            object: A UUID or slug to identify the object.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.patch(
            data={
                "api_slug": "people",
                "plural_noun": "People",
                "singular_noun": "Person",
            },
            object="people",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/objects/{object}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2ObjectsCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsCreateResponse:
        """
        Create an object

        Creates a new custom object in your workspace.

        Required scopes: `object_configuration:read-write`.

        POST /v2/objects

        Args:
            data: V2ObjectsCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.create(
            data={
                "api_slug": "people",
                "plural_noun": "People",
                "singular_noun": "Person",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/v2/objects",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncObjectsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.records = AsyncRecordsClient(base_client=self._base_client)

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ObjectsListResponse:
        """
        List objects

        Lists all system-defined and user-defined objects in your workspace.

        Required scopes: `object_configuration:read`.

        GET /v2/objects

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v2/objects",
            auth_names=["oauth2"],
            cast_to=models.V2ObjectsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, object: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ObjectsGetResponse:
        """
        Get an object

        Gets a single object by its `object_id` or slug.

        Required scopes: `object_configuration:read`.

        GET /v2/objects/{object}

        Args:
            object: A UUID or slug to identify the object.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.get(object="people")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/objects/{object}",
            auth_names=["oauth2"],
            cast_to=models.V2ObjectsGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: params.V2ObjectsPatchBodyData,
        object: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsPatchResponse:
        """
        Update an object

        Updates a single object. The object to be updated is identified by its `object_id`.

        Required scopes: `object_configuration:read-write`.

        PATCH /v2/objects/{object}

        Args:
            data: V2ObjectsPatchBodyData
            object: A UUID or slug to identify the object.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.patch(
            data={
                "api_slug": "people",
                "plural_noun": "People",
                "singular_noun": "Person",
            },
            object="people",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/objects/{object}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2ObjectsCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsCreateResponse:
        """
        Create an object

        Creates a new custom object in your workspace.

        Required scopes: `object_configuration:read-write`.

        POST /v2/objects

        Args:
            data: V2ObjectsCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.create(
            data={
                "api_slug": "people",
                "plural_noun": "People",
                "singular_noun": "Person",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/v2/objects",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsCreateResponse,
            request_options=request_options or default_request_options(),
        )
