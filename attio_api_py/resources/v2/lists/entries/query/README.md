
### List entries <a name="create"></a>

Lists entries in a given list, with the option to filter and sort results.

Required scopes: `list_entry:read`, `list_configuration:read`.

**API Endpoint**: `POST /v2/lists/{list}/entries/query`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `list` | ✓ | A UUID or slug to identify the list to retrieve entries from. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `filter` | ✗ | An object used to filter results to a subset of results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting). | `{"name": "Ada Lovelace"}` |
| `limit` | ✗ | The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination). | `500.0` |
| `offset` | ✗ | The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination). | `0.0` |
| `sorts` | ✗ | An object used to sort results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting). | `[{"attribute": "string", "direction": "asc"}]` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.query.create(
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    filter={"name": "Ada Lovelace"},
    limit=500.0,
    offset=0.0,
    sorts=[{"attribute": "string", "direction": "asc"}],
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.query.create(
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    filter={"name": "Ada Lovelace"},
    limit=500.0,
    offset=0.0,
    sorts=[{"attribute": "string", "direction": "asc"}],
)

```

#### Response

##### Type
[V2ListsEntriesQueryCreateResponse](/attio_api_py/types/models/v2_lists_entries_query_create_response.py)

##### Example
`{"data": [{"created_at": "2022-11-21T13:22:49.061281000Z", "entry_values": {}, "id": {"entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}]}`
