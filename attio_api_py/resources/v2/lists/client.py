import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
)
from attio_api_py.resources.v2.lists.entries import AsyncEntriesClient, EntriesClient
from attio_api_py.types import models, params


class ListsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.entries = EntriesClient(base_client=self._base_client)

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ListsListResponse:
        """
        List all lists

        List all lists that your access token has access to. lists are returned in the order that they are sorted in the sidebar.

        Required scopes: `list_configuration:read`.

        GET /v2/lists

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v2/lists",
            auth_names=["oauth2"],
            cast_to=models.V2ListsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, list_: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ListsGetResponse:
        """
        Get a list

        Gets a single list in your workspace that your access token has access to.

        Required scopes: `list_configuration:read`.

        GET /v2/lists/{list}

        Args:
            list: A UUID or slug to identify the list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.get(list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/lists/{list_}",
            auth_names=["oauth2"],
            cast_to=models.V2ListsGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: params.V2ListsPatchBodyData,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsPatchResponse:
        """
        Update a list

        Updates an existing list. Permissions for the list are controlled with the `workspace_access` and `workspace_member_access` parameters. Please note that lists must have either `workspace_access` set to `"full-access"` or one or more element of `workspace_member_access` with a `"full-access"` level. It is also possible to receive a `403` billing error if your workspace is not on a plan that supports either advanced workspace or workspace member level access for lists. Changing the parent object of a list is not possible through the API as it can have unintended side-effects that should be considered carefully. If you wish to carry out a parent object change you should do so through the UI.

        Required scopes: `list_configuration:read-write`.

        PATCH /v2/lists/{list}

        Args:
            data: V2ListsPatchBodyData
            list: A UUID or slug to identify the list to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.patch(
            data={
                "api_slug": "enterprise_sales",
                "name": "Enterprise Sales",
                "workspace_access": "read-and-write",
            },
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/lists/{list_}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2ListsCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsCreateResponse:
        """
        Create a list

        Creates a new list.

        Once you have your list, add attributes to it using the [Create attribute](/rest-api/endpoint-reference/attributes/create-an-attribute) API, and add records to it using the [Add records to list](/rest-api/endpoint-reference/entries/create-an-entry-add-record-to-list) API.

        New lists must specify which records can be added with the `parent_object` parameter which accepts either an object slug or an object ID. Permissions for the list are controlled with the `workspace_access` and `workspace_member_access` parameters.

        Please note that new lists must have either `workspace_access` set to `"full-access"` or one or more element of `workspace_member_access` with a `"full-access"` level. It is also possible to receive a `403` billing error if your workspace is not on a plan that supports either advanced workspace or workspace member-level access for lists.

        Required scopes: `list_configuration:read-write`.

        POST /v2/lists

        Args:
            data: V2ListsCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.create(
            data={
                "api_slug": "enterprise_sales",
                "name": "Enterprise Sales",
                "parent_object": "people",
                "workspace_access": "read-and-write",
                "workspace_member_access": [
                    {
                        "level": "read-and-write",
                        "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    }
                ],
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/v2/lists",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncListsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.entries = AsyncEntriesClient(base_client=self._base_client)

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ListsListResponse:
        """
        List all lists

        List all lists that your access token has access to. lists are returned in the order that they are sorted in the sidebar.

        Required scopes: `list_configuration:read`.

        GET /v2/lists

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v2/lists",
            auth_names=["oauth2"],
            cast_to=models.V2ListsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, list_: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2ListsGetResponse:
        """
        Get a list

        Gets a single list in your workspace that your access token has access to.

        Required scopes: `list_configuration:read`.

        GET /v2/lists/{list}

        Args:
            list: A UUID or slug to identify the list.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.get(list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/lists/{list_}",
            auth_names=["oauth2"],
            cast_to=models.V2ListsGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: params.V2ListsPatchBodyData,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsPatchResponse:
        """
        Update a list

        Updates an existing list. Permissions for the list are controlled with the `workspace_access` and `workspace_member_access` parameters. Please note that lists must have either `workspace_access` set to `"full-access"` or one or more element of `workspace_member_access` with a `"full-access"` level. It is also possible to receive a `403` billing error if your workspace is not on a plan that supports either advanced workspace or workspace member level access for lists. Changing the parent object of a list is not possible through the API as it can have unintended side-effects that should be considered carefully. If you wish to carry out a parent object change you should do so through the UI.

        Required scopes: `list_configuration:read-write`.

        PATCH /v2/lists/{list}

        Args:
            data: V2ListsPatchBodyData
            list: A UUID or slug to identify the list to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.patch(
            data={
                "api_slug": "enterprise_sales",
                "name": "Enterprise Sales",
                "workspace_access": "read-and-write",
            },
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/lists/{list_}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2ListsCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsCreateResponse:
        """
        Create a list

        Creates a new list.

        Once you have your list, add attributes to it using the [Create attribute](/rest-api/endpoint-reference/attributes/create-an-attribute) API, and add records to it using the [Add records to list](/rest-api/endpoint-reference/entries/create-an-entry-add-record-to-list) API.

        New lists must specify which records can be added with the `parent_object` parameter which accepts either an object slug or an object ID. Permissions for the list are controlled with the `workspace_access` and `workspace_member_access` parameters.

        Please note that new lists must have either `workspace_access` set to `"full-access"` or one or more element of `workspace_member_access` with a `"full-access"` level. It is also possible to receive a `403` billing error if your workspace is not on a plan that supports either advanced workspace or workspace member-level access for lists.

        Required scopes: `list_configuration:read-write`.

        POST /v2/lists

        Args:
            data: V2ListsCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.create(
            data={
                "api_slug": "enterprise_sales",
                "name": "Enterprise Sales",
                "parent_object": "people",
                "workspace_access": "read-and-write",
                "workspace_member_access": [
                    {
                        "level": "read-and-write",
                        "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    }
                ],
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/v2/lists",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsCreateResponse,
            request_options=request_options or default_request_options(),
        )
