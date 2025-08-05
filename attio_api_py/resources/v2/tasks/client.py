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


class TasksClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a task

        Delete a task by ID.

        Required scopes: `task:read-write`.

        DELETE /v2/tasks/{task_id}

        Args:
            task_id: The ID of the task to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.tasks.delete(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/v2/tasks/{task_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        assignee: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_completed: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sort: typing.Union[
            typing.Optional[
                typing_extensions.Literal["created_at:asc", "created_at:desc"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2TasksListResponse:
        """
        List tasks

        List all tasks. Results are sorted by creation date, from oldest to newest.

        Required scopes: `task:read`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        GET /v2/tasks

        Args:
            assignee: Filter tasks by workspace member assignees. Workspace members can be referenced by either their email address or ID. Pass an empty value or the string `null` to find tasks with no assignee.
            is_completed: Filter tasks by whether they have been completed. By default, both completed and non-completed tasks are returned. Specify `true` to only return completed tasks, or `false` to only return non-completed tasks.
            limit: The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination).
            linked_object: Pass a value to this parameter to filter results to only those tasks that contain the specified record in the `linked_records` property of the task. This parameter should identify the object that the linked record belongs to. For example, if filtering to tasks that link to a specific person record, this parameter should be `people`. If provided, `linked_record_id` must also be provided.
            linked_record_id: Pass a value to this parameter to filter results to only those tasks that contain the specified record in the `linked_records` property of the task. This parameter should contain the record ID of the linked record. If provided, `linked_object` must also be provided.
            offset: The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
            sort: Optionally sort the results. "created_at:asc" returns oldest results first, "created_at:desc" returns the newest results first. If unspecified, defaults to "created_at:asc" (oldest results first).
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.tasks.list(
            is_completed=True,
            limit=10,
            linked_object="people",
            linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
            offset=5,
            sort="created_at:desc",
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(assignee, type_utils.NotGiven):
            encode_query_param(
                _query,
                "assignee",
                to_encodable(item=assignee, dump_with=typing.Optional[str]),
                style="form",
                explode=True,
            )
        if not isinstance(is_completed, type_utils.NotGiven):
            encode_query_param(
                _query,
                "is_completed",
                to_encodable(item=is_completed, dump_with=bool),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(linked_object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_object",
                to_encodable(item=linked_object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(linked_record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_record_id",
                to_encodable(item=linked_record_id, dump_with=str),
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
        if not isinstance(sort, type_utils.NotGiven):
            encode_query_param(
                _query,
                "sort",
                to_encodable(
                    item=sort,
                    dump_with=typing_extensions.Literal[
                        "created_at:asc", "created_at:desc"
                    ],
                ),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/v2/tasks",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2TasksListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2TasksGetResponse:
        """
        Get a task

        Get a single task by ID.

        Required scopes: `task:read`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        GET /v2/tasks/{task_id}

        Args:
            task_id: The ID of the task.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.tasks.get(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/tasks/{task_id}",
            auth_names=["oauth2"],
            cast_to=models.V2TasksGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: params.V2TasksPatchBodyData,
        task_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2TasksPatchResponse:
        """
        Update a task

        Updates an existing task by `task_id`. At present, only the `deadline_at`, `is_completed`, `linked_records`, and `assignees` fields can be updated.

        Required scopes: `task:read-write`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        PATCH /v2/tasks/{task_id}

        Args:
            data: V2TasksPatchBodyData
            task_id: The ID of the task to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.tasks.patch(
            data={
                "deadline_at": "2023-01-01T15:00:00.000000000Z",
                "is_completed": False,
            },
            task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2TasksPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/tasks/{task_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2TasksPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2TasksCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2TasksCreateResponse:
        """
        Create a task

        Creates a new task.

        At present, tasks can only be created from plaintext without record reference formatting.

        Required scopes: `task:read-write`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        POST /v2/tasks

        Args:
            data: V2TasksCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.tasks.create(
            data={
                "assignees": [
                    {
                        "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                        "referenced_actor_type": "workspace-member",
                    }
                ],
                "content": "Follow up on current software solutions",
                "deadline_at": "2023-01-01T15:00:00.000000000Z",
                "format": "plaintext",
                "is_completed": False,
                "linked_records": [
                    {
                        "target_object": "people",
                        "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
                    }
                ],
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2TasksCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/v2/tasks",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2TasksCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncTasksClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a task

        Delete a task by ID.

        Required scopes: `task:read-write`.

        DELETE /v2/tasks/{task_id}

        Args:
            task_id: The ID of the task to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.tasks.delete(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/v2/tasks/{task_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        assignee: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_completed: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sort: typing.Union[
            typing.Optional[
                typing_extensions.Literal["created_at:asc", "created_at:desc"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2TasksListResponse:
        """
        List tasks

        List all tasks. Results are sorted by creation date, from oldest to newest.

        Required scopes: `task:read`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        GET /v2/tasks

        Args:
            assignee: Filter tasks by workspace member assignees. Workspace members can be referenced by either their email address or ID. Pass an empty value or the string `null` to find tasks with no assignee.
            is_completed: Filter tasks by whether they have been completed. By default, both completed and non-completed tasks are returned. Specify `true` to only return completed tasks, or `false` to only return non-completed tasks.
            limit: The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination).
            linked_object: Pass a value to this parameter to filter results to only those tasks that contain the specified record in the `linked_records` property of the task. This parameter should identify the object that the linked record belongs to. For example, if filtering to tasks that link to a specific person record, this parameter should be `people`. If provided, `linked_record_id` must also be provided.
            linked_record_id: Pass a value to this parameter to filter results to only those tasks that contain the specified record in the `linked_records` property of the task. This parameter should contain the record ID of the linked record. If provided, `linked_object` must also be provided.
            offset: The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
            sort: Optionally sort the results. "created_at:asc" returns oldest results first, "created_at:desc" returns the newest results first. If unspecified, defaults to "created_at:asc" (oldest results first).
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.tasks.list(
            is_completed=True,
            limit=10,
            linked_object="people",
            linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
            offset=5,
            sort="created_at:desc",
        )
        ```
        """
        _query: QueryParams = {}
        if not isinstance(assignee, type_utils.NotGiven):
            encode_query_param(
                _query,
                "assignee",
                to_encodable(item=assignee, dump_with=typing.Optional[str]),
                style="form",
                explode=True,
            )
        if not isinstance(is_completed, type_utils.NotGiven):
            encode_query_param(
                _query,
                "is_completed",
                to_encodable(item=is_completed, dump_with=bool),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(linked_object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_object",
                to_encodable(item=linked_object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(linked_record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_record_id",
                to_encodable(item=linked_record_id, dump_with=str),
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
        if not isinstance(sort, type_utils.NotGiven):
            encode_query_param(
                _query,
                "sort",
                to_encodable(
                    item=sort,
                    dump_with=typing_extensions.Literal[
                        "created_at:asc", "created_at:desc"
                    ],
                ),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/v2/tasks",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2TasksListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.V2TasksGetResponse:
        """
        Get a task

        Get a single task by ID.

        Required scopes: `task:read`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        GET /v2/tasks/{task_id}

        Args:
            task_id: The ID of the task.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.tasks.get(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/tasks/{task_id}",
            auth_names=["oauth2"],
            cast_to=models.V2TasksGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: params.V2TasksPatchBodyData,
        task_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2TasksPatchResponse:
        """
        Update a task

        Updates an existing task by `task_id`. At present, only the `deadline_at`, `is_completed`, `linked_records`, and `assignees` fields can be updated.

        Required scopes: `task:read-write`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        PATCH /v2/tasks/{task_id}

        Args:
            data: V2TasksPatchBodyData
            task_id: The ID of the task to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.tasks.patch(
            data={
                "deadline_at": "2023-01-01T15:00:00.000000000Z",
                "is_completed": False,
            },
            task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2TasksPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/tasks/{task_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2TasksPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2TasksCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2TasksCreateResponse:
        """
        Create a task

        Creates a new task.

        At present, tasks can only be created from plaintext without record reference formatting.

        Required scopes: `task:read-write`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

        POST /v2/tasks

        Args:
            data: V2TasksCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.tasks.create(
            data={
                "assignees": [
                    {
                        "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                        "referenced_actor_type": "workspace-member",
                    }
                ],
                "content": "Follow up on current software solutions",
                "deadline_at": "2023-01-01T15:00:00.000000000Z",
                "format": "plaintext",
                "is_completed": False,
                "linked_records": [
                    {
                        "target_object": "people",
                        "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
                    }
                ],
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2TasksCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/v2/tasks",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2TasksCreateResponse,
            request_options=request_options or default_request_options(),
        )
