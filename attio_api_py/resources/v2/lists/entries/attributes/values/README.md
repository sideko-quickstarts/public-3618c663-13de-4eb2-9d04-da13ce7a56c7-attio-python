
### List attribute values for a list entry <a name="list"></a>

Gets all values for a given attribute on a list entry. This endpoint has the ability to return all historic values using the `show_historic` query param. Historic values are sorted from oldest to newest (by `active_from`).

Required scopes: `list_entry:read`, `list_configuration:read`.

**API Endpoint**: `GET /v2/lists/{list}/entries/{entry_id}/attributes/{attribute}/values`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute you want to query values on. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `entry_id` | ✓ | A UUID identifying the entry. | `"2e6e29ea-c4e0-4f44-842d-78a891f8c156"` |
| `list` | ✓ | A UUID or slug identifying the list the entry is in. | `"enterprise_sales"` |
| `limit` | ✗ | The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `offset` | ✗ | The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |
| `show_historic` | ✗ | If `true`, the endpoint will return all historic values for the attribute. If `false`, the endpoint will only return the currently active value(s). Defaults to `false`. Can only be set to `true` for attributes which support historic data; the endpoint will throw if set to `true` for non-historic attributes. | `True` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.entries.attributes.values.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="enterprise_sales",
    limit=10,
    offset=5,
    show_historic=True,
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.entries.attributes.values.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
    list_="enterprise_sales",
    limit=10,
    offset=5,
    show_historic=True,
)

```

#### Response

##### Type
[V2ListsEntriesAttributesValuesListResponse](/attio_api_py/types/models/v2_lists_entries_attributes_values_list_response.py)

##### Example
`{"data": [{"active_from": "2023-01-01T15:00:00.000000000Z", "active_until": "2023-01-01T15:00:00.000000000Z", "attribute_type": "actor-reference", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}]}`
