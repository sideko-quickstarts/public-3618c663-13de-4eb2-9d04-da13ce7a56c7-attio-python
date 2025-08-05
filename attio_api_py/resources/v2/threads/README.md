
### List threads <a name="list"></a>

List threads of comments on a record or list entry.

To view threads on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

To view threads on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

Required scopes: `comment:read`.

**API Endpoint**: `GET /v2/threads`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `entry_id` | ✗ | Use this parameter to filter to threads on a specific entry. Must be passed with `list`. | `"2e6e29ea-c4e0-4f44-842d-78a891f8c156"` |
| `limit` | ✗ | The maximum number of results to return. The default is `10` and the maximum is `50`. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `list` | ✗ | Use this parameter to filter to threads on a specific entry. Must be passed with `entry_id`. Accepts either a slug or an ID. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `object` | ✗ | Use this parameter to filter to threads on a specific record. Must be passed with `record_id`. Accepts either a slug or an ID. | `"people"` |
| `offset` | ✗ | The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |
| `record_id` | ✗ | Use this parameter to filter to threads on a specific record. Must be passed with `object`. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.threads.list(
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    limit=10,
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    object="people",
    offset=5,
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.threads.list(
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    limit=10,
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    object="people",
    offset=5,
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Response

##### Type
[V2ThreadsListResponse](/attio_api_py/types/models/v2_threads_list_response.py)

##### Example
`{"data": [{"comments": [{"author": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "content_plaintext": "Let's go ahead and close this deal, alice@attio.com.", "created_at": "2023-01-01T15:00:00.000000000Z", "entry": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0"}, "id": {"comment_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "record": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b"}, "resolved_at": "2023-01-01T15:00:00.000000000Z", "resolved_by": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"}], "created_at": "2023-01-01T15:00:00.000000000Z", "id": {"thread_id": "a649e4d9-435c-43fb-83ba-847b4876f27a", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}}]}`

### Get a thread <a name="get"></a>

Get all comments in a thread.

To view threads on records, you will need the `object_configuration:read` and `record_permission:read` scopes.

To view threads on list entries, you will need the `list_configuration:read` and `list_entry:read` scopes.

Required scopes: `comment:read`.

**API Endpoint**: `GET /v2/threads/{thread_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `thread_id` | ✓ | A UUID which identifies the thread. | `"a649e4d9-435c-43fb-83ba-847b4876f27a"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.threads.get(thread_id="a649e4d9-435c-43fb-83ba-847b4876f27a")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.threads.get(thread_id="a649e4d9-435c-43fb-83ba-847b4876f27a")

```

#### Response

##### Type
[V2ThreadsGetResponse](/attio_api_py/types/models/v2_threads_get_response.py)

##### Example
`{"data": {"comments": [{"author": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "content_plaintext": "Let's go ahead and close this deal, alice@attio.com.", "created_at": "2023-01-01T15:00:00.000000000Z", "entry": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0"}, "id": {"comment_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "record": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b"}, "resolved_at": "2023-01-01T15:00:00.000000000Z", "resolved_by": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "thread_id": "aa1dc1d9-93ac-4c6c-987e-16b6eea9aab2"}], "created_at": "2023-01-01T15:00:00.000000000Z", "id": {"thread_id": "a649e4d9-435c-43fb-83ba-847b4876f27a", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}}}`
