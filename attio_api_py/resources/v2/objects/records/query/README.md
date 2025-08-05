
### List records <a name="create"></a>

Lists people, company or other records, with the option to filter and sort results.

Required scopes: `record_permission:read`, `object_configuration:read`.

**API Endpoint**: `POST /v2/objects/{object}/records/query`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `object` | ✓ | A UUID or slug to identify the object to list records for. | `"people"` |
| `filter` | ✗ | An object used to filter results to a subset of results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting). | `{"name": "Ada Lovelace"}` |
| `limit` | ✗ | The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination). | `500.0` |
| `offset` | ✗ | The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination). | `0.0` |
| `sorts` | ✗ | An object used to sort results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting). | `[{"attribute": "string", "direction": "asc"}]` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.query.create(
    object="people",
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
res = await client.v2.objects.records.query.create(
    object="people",
    filter={"name": "Ada Lovelace"},
    limit=500.0,
    offset=0.0,
    sorts=[{"attribute": "string", "direction": "asc"}],
)

```

#### Response

##### Type
[V2ObjectsRecordsQueryCreateResponse](/attio_api_py/types/models/v2_objects_records_query_create_response.py)

##### Example
`{"data": [{"created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "values": {}, "web_url": "https://app.attio.com/salarya/person/bf071e1f-6035-429d-b874-d83ea64ea13b"}]}`
