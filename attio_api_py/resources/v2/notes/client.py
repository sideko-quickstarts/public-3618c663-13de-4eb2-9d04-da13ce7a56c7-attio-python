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
from attio_api_py.types import models, params


class NotesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self, *, note_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a note

        Delete a single note by ID.

        Required scopes: `note:read-write`.

        DELETE /v2/notes/{note_id}

        Args:
            note_id: A UUID which identifies the note to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.notes.delete(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/v2/notes/{note_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        parent_object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        parent_record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2NotesListResponse:
        """
        List notes

        List notes for all records or for a specific record.

        Required scopes: `note:read`, `object_configuration:read`, `record_permission:read`.

        GET /v2/notes

        Args:
            limit: The maximum number of results to return. The default is `10` and the maximum is `50`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            parent_object: The slug or ID of the parent object the notes belong to.
            parent_record_id: The ID of the parent record the notes belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.notes.list(
            limit=10,
            offset=5,
            parent_object="people",
            parent_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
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
        if not isinstance(parent_object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "parent_object",
                to_encodable(item=parent_object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(parent_record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "parent_record_id",
                to_encodable(item=parent_record_id, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/v2/notes",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2NotesListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, note_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2NotesGetResponse:
        """
        Get a note

        Get a single note by ID.

        Required scopes: `note:read`, `object_configuration:read`, `record_permission:read`.

        GET /v2/notes/{note_id}

        Args:
            note_id: A UUID which identifies the note.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.notes.get(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/notes/{note_id}",
            auth_names=["oauth2"],
            cast_to=models.V2NotesGetResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2NotesCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2NotesCreateResponse:
        """
        Create a note

        Creates a new note for a given record.

        Required scopes: `note:read-write`, `object_configuration:read`, `record_permission:read`.

        POST /v2/notes

        Args:
            data: V2NotesCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.notes.create(
            data={
                "content": "# Meeting Recap: Q4 Planning\n\n**Date:** 2023-10-26\n**Attendees:** Alex, Jamie, Casey\n\n## Key Discussion Points\n\n- Reviewed Q3 performance metrics.\n- Brainstormed key initiatives for Q4.\n- Discussed budget allocation for ==Project Phoenix==.\n\n## Action Items\n\n1. Alex to finalize Q4 roadmap by EOD Friday.\n2. Jamie to schedule follow-up with [Marketing Team](https://app.attio.com/teams/marketing).\n3. Casey to draft initial budget for ~~Project Chimera~~ (now deferred).\n\n*Next steps: Review draft roadmap next week.*",
                "created_at": "2023-01-01T15:00:00.000000000Z",
                "format": "markdown",
                "parent_object": "people",
                "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
                "title": "Initial Prospecting Call Summary",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2NotesCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/v2/notes",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2NotesCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncNotesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self, *, note_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a note

        Delete a single note by ID.

        Required scopes: `note:read-write`.

        DELETE /v2/notes/{note_id}

        Args:
            note_id: A UUID which identifies the note to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.notes.delete(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/v2/notes/{note_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        parent_object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        parent_record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2NotesListResponse:
        """
        List notes

        List notes for all records or for a specific record.

        Required scopes: `note:read`, `object_configuration:read`, `record_permission:read`.

        GET /v2/notes

        Args:
            limit: The maximum number of results to return. The default is `10` and the maximum is `50`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination).
            parent_object: The slug or ID of the parent object the notes belong to.
            parent_record_id: The ID of the parent record the notes belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.notes.list(
            limit=10,
            offset=5,
            parent_object="people",
            parent_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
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
        if not isinstance(parent_object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "parent_object",
                to_encodable(item=parent_object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(parent_record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "parent_record_id",
                to_encodable(item=parent_record_id, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/v2/notes",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2NotesListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, note_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2NotesGetResponse:
        """
        Get a note

        Get a single note by ID.

        Required scopes: `note:read`, `object_configuration:read`, `record_permission:read`.

        GET /v2/notes/{note_id}

        Args:
            note_id: A UUID which identifies the note.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.notes.get(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/notes/{note_id}",
            auth_names=["oauth2"],
            cast_to=models.V2NotesGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2NotesCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2NotesCreateResponse:
        """
        Create a note

        Creates a new note for a given record.

        Required scopes: `note:read-write`, `object_configuration:read`, `record_permission:read`.

        POST /v2/notes

        Args:
            data: V2NotesCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.notes.create(
            data={
                "content": "# Meeting Recap: Q4 Planning\n\n**Date:** 2023-10-26\n**Attendees:** Alex, Jamie, Casey\n\n## Key Discussion Points\n\n- Reviewed Q3 performance metrics.\n- Brainstormed key initiatives for Q4.\n- Discussed budget allocation for ==Project Phoenix==.\n\n## Action Items\n\n1. Alex to finalize Q4 roadmap by EOD Friday.\n2. Jamie to schedule follow-up with [Marketing Team](https://app.attio.com/teams/marketing).\n3. Casey to draft initial budget for ~~Project Chimera~~ (now deferred).\n\n*Next steps: Review draft roadmap next week.*",
                "created_at": "2023-01-01T15:00:00.000000000Z",
                "format": "markdown",
                "parent_object": "people",
                "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
                "title": "Initial Prospecting Call Summary",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2NotesCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/v2/notes",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2NotesCreateResponse,
            request_options=request_options or default_request_options(),
        )
