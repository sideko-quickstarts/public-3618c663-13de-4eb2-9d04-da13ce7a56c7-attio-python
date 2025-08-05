
### Delete a task <a name="delete"></a>

Delete a task by ID.

Required scopes: `task:read-write`.

**API Endpoint**: `DELETE /v2/tasks/{task_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `task_id` | ✓ | The ID of the task to delete. | `"649e34f4-c39a-4f4d-99ef-48a36bef8f04"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.tasks.delete(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.tasks.delete(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")

```

### List tasks <a name="list"></a>

List all tasks. Results are sorted by creation date, from oldest to newest.

Required scopes: `task:read`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

**API Endpoint**: `GET /v2/tasks`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `assignee` | ✗ | Filter tasks by workspace member assignees. Workspace members can be referenced by either their email address or ID. Pass an empty value or the string `null` to find tasks with no assignee. | `"string"` |
| `is_completed` | ✗ | Filter tasks by whether they have been completed. By default, both completed and non-completed tasks are returned. Specify `true` to only return completed tasks, or `false` to only return non-completed tasks. | `True` |
| `limit` | ✗ | The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `linked_object` | ✗ | Pass a value to this parameter to filter results to only those tasks that contain the specified record in the `linked_records` property of the task. This parameter should identify the object that the linked record belongs to. For example, if filtering to tasks that link to a specific person record, this parameter should be `people`. If provided, `linked_record_id` must also be provided. | `"people"` |
| `linked_record_id` | ✗ | Pass a value to this parameter to filter results to only those tasks that contain the specified record in the `linked_records` property of the task. This parameter should contain the record ID of the linked record. If provided, `linked_object` must also be provided. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |
| `offset` | ✗ | The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |
| `sort` | ✗ | Optionally sort the results. "created_at:asc" returns oldest results first, "created_at:desc" returns the newest results first. If unspecified, defaults to "created_at:asc" (oldest results first). | `"created_at:desc"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.tasks.list(
    is_completed=True,
    limit=10,
    linked_object="people",
    linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    offset=5,
    sort="created_at:desc",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.tasks.list(
    is_completed=True,
    limit=10,
    linked_object="people",
    linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    offset=5,
    sort="created_at:desc",
)

```

#### Response

##### Type
[V2TasksListResponse](/attio_api_py/types/models/v2_tasks_list_response.py)

##### Example
`{"data": [{"assignees": [{"referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}], "content_plaintext": "Follow up on current software solutions", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "deadline_at": "2023-01-01", "id": {"task_id": "649e34f4-c39a-4f4d-99ef-48a36bef8f04", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_completed": False, "linked_records": [{"target_object_id": "people", "target_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}]}]}`

### Get a task <a name="get"></a>

Get a single task by ID.

Required scopes: `task:read`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

**API Endpoint**: `GET /v2/tasks/{task_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `task_id` | ✓ | The ID of the task. | `"649e34f4-c39a-4f4d-99ef-48a36bef8f04"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.tasks.get(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.tasks.get(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")

```

#### Response

##### Type
[V2TasksGetResponse](/attio_api_py/types/models/v2_tasks_get_response.py)

##### Example
`{"data": {"assignees": [{"referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}], "content_plaintext": "Follow up on current software solutions", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "deadline_at": "2023-01-01", "id": {"task_id": "649e34f4-c39a-4f4d-99ef-48a36bef8f04", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_completed": False, "linked_records": [{"target_object_id": "people", "target_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}]}}`

### Update a task <a name="patch"></a>

Updates an existing task by `task_id`. At present, only the `deadline_at`, `is_completed`, `linked_records`, and `assignees` fields can be updated.

Required scopes: `task:read-write`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

**API Endpoint**: `PATCH /v2/tasks/{task_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"deadline_at": "2023-01-01T15:00:00.000000000Z", "is_completed": False}` |
| `task_id` | ✓ | The ID of the task to update. | `"649e34f4-c39a-4f4d-99ef-48a36bef8f04"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.tasks.patch(
    data={"deadline_at": "2023-01-01T15:00:00.000000000Z", "is_completed": False},
    task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.tasks.patch(
    data={"deadline_at": "2023-01-01T15:00:00.000000000Z", "is_completed": False},
    task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04",
)

```

#### Response

##### Type
[V2TasksPatchResponse](/attio_api_py/types/models/v2_tasks_patch_response.py)

##### Example
`{"data": {"assignees": [{"referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}], "content_plaintext": "Follow up on current software solutions", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "deadline_at": "2023-01-01", "id": {"task_id": "649e34f4-c39a-4f4d-99ef-48a36bef8f04", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_completed": False, "linked_records": [{"target_object_id": "people", "target_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}]}}`

### Create a task <a name="create"></a>

Creates a new task.

At present, tasks can only be created from plaintext without record reference formatting.

Required scopes: `task:read-write`, `object_configuration:read`, `record_permission:read`, `user_management:read`.

**API Endpoint**: `POST /v2/tasks`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"assignees": [{"referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}], "content": "Follow up on current software solutions", "deadline_at": "2023-01-01T15:00:00.000000000Z", "format": "plaintext", "is_completed": False, "linked_records": [{"target_object": "people", "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a"}]}` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.tasks.create(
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

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.tasks.create(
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

#### Response

##### Type
[V2TasksCreateResponse](/attio_api_py/types/models/v2_tasks_create_response.py)

##### Example
`{"data": {"assignees": [{"referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}], "content_plaintext": "Follow up on current software solutions", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "deadline_at": "2023-01-01", "id": {"task_id": "649e34f4-c39a-4f4d-99ef-48a36bef8f04", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_completed": False, "linked_records": [{"target_object_id": "people", "target_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}]}}`
