
### List record attribute values <a name="list"></a>

Gets all values for a given attribute on a record. Historic values can be queried using the `show_historic` query param. Historic values cannot be queried on COMINT (Communication Intelligence) or enriched attributes and the endpoint will return a 400 error if this is attempted. Historic values are sorted from oldest to newest (by `active_from`). Some attributes are subject to billing status and will return an empty array of values if theworkspace being queried does not have the required billing flag enabled.

Required scopes: `record_permission:read`, `object_configuration:read`.

**API Endpoint**: `GET /v2/objects/{object}/records/{record_id}/attributes/{attribute}/values`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute you want to query values on. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `object` | ✓ | A UUID or slug to identify the object the record belongs to. | `"people"` |
| `record_id` | ✓ | A UUID to identify the record you want to query values on. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |
| `limit` | ✗ | The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `offset` | ✗ | The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |
| `show_historic` | ✗ | If `true`, the endpoint will return all historic values for the attribute. If `false`, the endpoint will only return the currently active value(s). Defaults to `false`. Cannot be set to `true` for COMINT attributes or enriched attributes on people/company objects. | `True` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.attributes.values.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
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
res = await client.v2.objects.records.attributes.values.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    limit=10,
    offset=5,
    show_historic=True,
)

```

#### Response

##### Type
[V2ObjectsRecordsAttributesValuesListResponse](/attio_api_py/types/models/v2_objects_records_attributes_values_list_response.py)

##### Example
`{"data": [{"active_from": "2023-01-01T15:00:00.000000000Z", "active_until": "2023-01-01T15:00:00.000000000Z", "attribute_type": "actor-reference", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "referenced_actor_type": "workspace-member"}]}`
