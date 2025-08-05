
### List record entries <a name="list"></a>

List all entries, across all lists, for which this record is the parent.

Required scopes: `record_permission:read`, `object_configuration:read`, `list_entry:read`.

**API Endpoint**: `GET /v2/objects/{object}/records/{record_id}/entries`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `object` | ✓ | A UUID or slug identifying the object that the record belongs to. | `"people"` |
| `record_id` | ✓ | A UUID identifying the record. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |
| `limit` | ✗ | The maximum number of results to return. The default is `100` and the maximum is `1000`. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `offset` | ✗ | The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.entries.list(
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    limit=10,
    offset=5,
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.entries.list(
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    limit=10,
    offset=5,
)

```

#### Response

##### Type
[V2ObjectsRecordsEntriesListResponse](/attio_api_py/types/models/v2_objects_records_entries_list_response.py)

##### Example
`{"data": [{"created_at": "2022-11-21T13:22:49.061281000Z", "entry_id": "2e6e29ea-c4e0-4f44-842d-78a891f8c156", "list_api_slug": "hiring-engineering", "list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0"}]}`
