
### Delete a list entry <a name="delete"></a>

Deletes a single list entry by its `entry_id`.

Required scopes: `list_entry:read-write`, `list_configuration:read`.

**API Endpoint**: `DELETE /v2/lists/{list}/entries/{entry_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `entry_id` | ✓ | A UUID identifying the entry to delete. | `"2e6e29ea-c4e0-4f44-842d-78a891f8c156"` |
| `list` | ✓ | A UUID or slug identifying the list the entry is in. | `"enterprise_sales"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.delete(
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156", list_="enterprise_sales"
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.delete(
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156", list_="enterprise_sales"
)

```

### Get a list entry <a name="get"></a>

Gets a single list entry by its `entry_id`.

Required scopes: `list_entry:read`, `list_configuration:read`.

**API Endpoint**: `GET /v2/lists/{list}/entries/{entry_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `entry_id` | ✓ | A UUID identifying the entry. | `"2e6e29ea-c4e0-4f44-842d-78a891f8c156"` |
| `list` | ✓ | A UUID or slug identifying the list the entry is in. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.get(
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.get(
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Response

##### Type
[V2ListsEntriesGetResponse](/attio_api_py/types/models/v2_lists_entries_get_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "entry_values": {}, "id": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}}`

### Update a list entry (append multiselect values) <a name="patch"></a>

Use this endpoint to update list entries by `entry_id`. If the update payload includes multiselect attributes, the values supplied will be created and prepended to the list of values that already exist (if any). Use the `PUT` endpoint to overwrite or remove multiselect attribute values.

Required scopes: `list_entry:read-write`, `list_configuration:read`.

**API Endpoint**: `PATCH /v2/lists/{list}/entries/{entry_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"entry_values": {}}` |
| `entry_id` | ✓ | A UUID of the list entry to update. | `"2e6e29ea-c4e0-4f44-842d-78a891f8c156"` |
| `list` | ✓ | A UUID or slug of the list the list entry belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.patch(
    data={"entry_values": {}},
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.patch(
    data={"entry_values": {}},
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Response

##### Type
[V2ListsEntriesPatchResponse](/attio_api_py/types/models/v2_lists_entries_patch_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "entry_values": {}, "id": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}}`

### Create an entry (add record to list) <a name="create"></a>

Adds a record to a list as a new list entry. This endpoint will throw on conflicts of unique attributes. Multiple list entries are allowed for the same parent record

Required scopes: `list_entry:read-write`, `list_configuration:read`.

**API Endpoint**: `POST /v2/lists/{list}/entries`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"entry_values": {}, "parent_object": "string", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}` |
| `list` | ✓ | The UUID or slug identifying the list that the created list entry should belong to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.create(
    data={
        "entry_values": {},
        "parent_object": "string",
        "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
    },
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.create(
    data={
        "entry_values": {},
        "parent_object": "string",
        "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
    },
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Response

##### Type
[V2ListsEntriesCreateResponse](/attio_api_py/types/models/v2_lists_entries_create_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "entry_values": {}, "id": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}}`

### Assert a list entry by parent <a name="update"></a>

Use this endpoint to create or update a list entry for a given parent record. If an entry with the specified parent record is found, that entry will be updated. If no such entry is found, a new entry will be created instead. If there are multiple entries with the same parent record, this endpoint with return the "MULTIPLE_MATCH_RESULTS" error. When writing to multi-select attributes, all values will be either created or deleted as necessary to match the list of values supplied in the request body.

Required scopes: `list_entry:read-write`, `list_configuration:read`.

**API Endpoint**: `PUT /v2/lists/{list}/entries`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"entry_values": {}, "parent_object": "string", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}` |
| `list` | ✓ | A UUID or slug of the list the list entry belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.update(
    data={
        "entry_values": {},
        "parent_object": "string",
        "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
    },
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.update(
    data={
        "entry_values": {},
        "parent_object": "string",
        "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
    },
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Response

##### Type
[V2ListsEntriesUpdateResponse](/attio_api_py/types/models/v2_lists_entries_update_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "entry_values": {}, "id": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}}`

### Update a list entry (overwrite multiselect values) <a name="update_1"></a>

Use this endpoint to update list entries by `entry_id`. If the update payload includes multiselect attributes, the values supplied will overwrite/remove the list of values that already exist (if any). Use the `PATCH` endpoint to add multiselect attribute values without removing those value that already exist.

Required scopes: `list_entry:read-write`, `list_configuration:read`.

**API Endpoint**: `PUT /v2/lists/{list}/entries/{entry_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"entry_values": {}}` |
| `entry_id` | ✓ | A UUID of the list entry to update. | `"2e6e29ea-c4e0-4f44-842d-78a891f8c156"` |
| `list` | ✓ | A UUID or slug of the list the list entry belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.update_1(
    data={"entry_values": {}},
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.update_1(
    data={"entry_values": {}},
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Response

##### Type
[V2ListsEntriesUpdate1Response](/attio_api_py/types/models/v2_lists_entries_update1_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "entry_values": {}, "id": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}}`
