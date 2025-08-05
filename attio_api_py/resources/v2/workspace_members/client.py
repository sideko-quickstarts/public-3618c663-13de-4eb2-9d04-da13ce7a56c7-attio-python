import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)
from attio_api_py.types import models


class WorkspaceMembersClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2WorkspaceMembersListResponse:
        """
        List workspace members

        Lists all workspace members in the workspace.

        Required scopes: `user_management:read`.

        GET /v2/workspace_members

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.workspace_members.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v2/workspace_members",
            auth_names=["oauth2"],
            cast_to=models.V2WorkspaceMembersListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        workspace_member_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WorkspaceMembersGetResponse:
        """
        Get a workspace member

        Gets a single workspace member by ID.

        Required scopes: `user_management:read`.

        GET /v2/workspace_members/{workspace_member_id}

        Args:
            workspace_member_id: A UUID to identify the workspace member.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.workspace_members.get(
            workspace_member_id="50cf242c-7fa3-4cad-87d0-75b1af71c57b"
        )
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/workspace_members/{workspace_member_id}",
            auth_names=["oauth2"],
            cast_to=models.V2WorkspaceMembersGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncWorkspaceMembersClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2WorkspaceMembersListResponse:
        """
        List workspace members

        Lists all workspace members in the workspace.

        Required scopes: `user_management:read`.

        GET /v2/workspace_members

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.workspace_members.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v2/workspace_members",
            auth_names=["oauth2"],
            cast_to=models.V2WorkspaceMembersListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        workspace_member_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WorkspaceMembersGetResponse:
        """
        Get a workspace member

        Gets a single workspace member by ID.

        Required scopes: `user_management:read`.

        GET /v2/workspace_members/{workspace_member_id}

        Args:
            workspace_member_id: A UUID to identify the workspace member.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.workspace_members.get(
            workspace_member_id="50cf242c-7fa3-4cad-87d0-75b1af71c57b"
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/workspace_members/{workspace_member_id}",
            auth_names=["oauth2"],
            cast_to=models.V2WorkspaceMembersGetResponse,
            request_options=request_options or default_request_options(),
        )
