import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
)
from attio_api_py.types import models, params


class CommentsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self,
        *,
        comment_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a comment

        Deletes a comment by ID. If deleting a comment at the head of a thread, all messages in the thread are also deleted.

        Required scopes: `comment:read-write`.

        DELETE /v2/comments/{comment_id}

        Args:
            comment_id: The ID of the comment to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.comments.delete(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/v2/comments/{comment_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        comment_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2CommentsGetResponse:
        """
        Get a comment

        Get a single comment by ID.

        To view comments on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To view comments on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read`.

        GET /v2/comments/{comment_id}

        Args:
            comment_id: A UUID which identifies the comment.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.comments.get(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/comments/{comment_id}",
            auth_names=["oauth2"],
            cast_to=models.V2CommentsGetResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: typing.Union[
            params.V2CommentsCreateBodyDataObj0,
            params.V2CommentsCreateBodyDataObj1,
            params.V2CommentsCreateBodyDataObj2,
        ],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2CommentsCreateResponse:
        """
        Create a comment

        Creates a new comment related to an existing thread, record or entry.

        To create comments on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To create comments on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read-write`.

        POST /v2/comments

        Args:
            data: typing.Union[V2CommentsCreateBodyDataObj0, V2CommentsCreateBodyDataObj1, V2CommentsCreateBodyDataObj2]
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.comments.create(
            data={
                "author": {
                    "id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    "type_": "workspace-member",
                },
                "content": "If I put the email address of my colleague on Attio in here, e.g. alice@attio.com, they will be notified. Other emails (e.g. person@example.com) will be turned into clickable links.",
                "created_at": "2023-01-01T15:00:00.000000000Z",
                "format": "plaintext",
                "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2CommentsCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/v2/comments",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2CommentsCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncCommentsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self,
        *,
        comment_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a comment

        Deletes a comment by ID. If deleting a comment at the head of a thread, all messages in the thread are also deleted.

        Required scopes: `comment:read-write`.

        DELETE /v2/comments/{comment_id}

        Args:
            comment_id: The ID of the comment to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.comments.delete(
            comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"
        )
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/v2/comments/{comment_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        comment_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2CommentsGetResponse:
        """
        Get a comment

        Get a single comment by ID.

        To view comments on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To view comments on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read`.

        GET /v2/comments/{comment_id}

        Args:
            comment_id: A UUID which identifies the comment.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.comments.get(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/comments/{comment_id}",
            auth_names=["oauth2"],
            cast_to=models.V2CommentsGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: typing.Union[
            params.V2CommentsCreateBodyDataObj0,
            params.V2CommentsCreateBodyDataObj1,
            params.V2CommentsCreateBodyDataObj2,
        ],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2CommentsCreateResponse:
        """
        Create a comment

        Creates a new comment related to an existing thread, record or entry.

        To create comments on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

        To create comments on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

        Required scopes: `comment:read-write`.

        POST /v2/comments

        Args:
            data: typing.Union[V2CommentsCreateBodyDataObj0, V2CommentsCreateBodyDataObj1, V2CommentsCreateBodyDataObj2]
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.comments.create(
            data={
                "author": {
                    "id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    "type_": "workspace-member",
                },
                "content": "If I put the email address of my colleague on Attio in here, e.g. alice@attio.com, they will be notified. Other emails (e.g. person@example.com) will be turned into clickable links.",
                "created_at": "2023-01-01T15:00:00.000000000Z",
                "format": "plaintext",
                "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2CommentsCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/v2/comments",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2CommentsCreateResponse,
            request_options=request_options or default_request_options(),
        )
