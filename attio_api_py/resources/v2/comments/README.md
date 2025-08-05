
### Delete a comment <a name="delete"></a>

Deletes a comment by ID. If deleting a comment at the head of a thread, all messages in the thread are also deleted.

Required scopes: `comment:read-write`.

**API Endpoint**: `DELETE /v2/comments/{comment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `comment_id` | ✓ | The ID of the comment to delete. | `"aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.comments.delete(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.comments.delete(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")

```

### Get a comment <a name="get"></a>

Get a single comment by ID.

To view comments on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

To view comments on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

Required scopes: `comment:read`.

**API Endpoint**: `GET /v2/comments/{comment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `comment_id` | ✓ | A UUID which identifies the comment. | `"aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.comments.get(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.comments.get(comment_id="aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2")

```

#### Response

##### Type
[V2CommentsGetResponse](/attio_api_py/types/models/v2_comments_get_response.py)

##### Example
`{"data": {"author": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "content_plaintext": "Let's go ahead and close this deal, alice@attio.com.", "created_at": "2023-01-01T15:00:00.000000000Z", "entry": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0"}, "id": {"comment_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "record": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b"}, "resolved_at": "2023-01-01T15:00:00.000000000Z", "resolved_by": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"}}`

### Create a comment <a name="create"></a>

Creates a new comment related to an existing thread, record or entry.

To create comments on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

To create comments on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

Required scopes: `comment:read-write`.

**API Endpoint**: `POST /v2/comments`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"author": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "content": "If I put the email address of my colleague on Attio in here, e.g. alice@attio.com, they will be notified. Other emails (e.g. person@example.com) will be turned into clickable links.", "created_at": "2023-01-01T15:00:00.000000000Z", "format": "plaintext", "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"}` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.comments.create(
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

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.comments.create(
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

#### Response

##### Type
[V2CommentsCreateResponse](/attio_api_py/types/models/v2_comments_create_response.py)

##### Example
`{"data": {"author": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "content_plaintext": "Let's go ahead and close this deal, alice@attio.com.", "created_at": "2023-01-01T15:00:00.000000000Z", "entry": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0"}, "id": {"comment_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "record": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b"}, "resolved_at": "2023-01-01T15:00:00.000000000Z", "resolved_by": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"}}`
