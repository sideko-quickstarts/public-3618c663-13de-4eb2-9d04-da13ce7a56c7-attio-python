
### Delete a record <a name="delete"></a>

Deletes a single record (e.g. a company or person) by ID.

Required scopes: `object_configuration:read`, `record_permission:read-write`.

**API Endpoint**: `DELETE /v2/objects/{object}/records/{record_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `object` | ✓ | The UUID or slug of the object the record belongs to. | `"people"` |
| `record_id` | ✓ | The UUID of the record to delete. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.delete(
    object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.delete(
    object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
)

```

### Get a record <a name="get"></a>

Gets a single person, company or other record by its `record_id`.

Required scopes: `record_permission:read`, `object_configuration:read`.

**API Endpoint**: `GET /v2/objects/{object}/records/{record_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `object` | ✓ | A UUID or slug identifying the object that the record belongs to. | `"people"` |
| `record_id` | ✓ | A UUID identifying the record. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.get(
    object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.get(
    object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
)

```

#### Response

##### Type
[V2ObjectsRecordsGetResponse](/attio_api_py/types/models/v2_objects_records_get_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "values": {}, "web_url": "https://app.attio.com/salarya/person/bf071e1f-6035-429d-b874-d83ea64ea13b"}}`

### Update a record (append multiselect values) <a name="patch"></a>

Use this endpoint to update people, companies, and other records by `record_id`. If the update payload includes multiselect attributes, the values supplied will be created and prepended to the list of values that already exist (if any). Use the `PUT` endpoint to overwrite or remove multiselect attribute values.

Required scopes: `record_permission:read-write`, `object_configuration:read`.

**API Endpoint**: `PATCH /v2/objects/{object}/records/{record_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"values": {}}` |
| `object` | ✓ | A UUID or slug of the object the record belongs to. | `"people"` |
| `record_id` | ✓ | A UUID of the record to update. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.patch(
    data={"values": {}},
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.patch(
    data={"values": {}},
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Response

##### Type
[V2ObjectsRecordsPatchResponse](/attio_api_py/types/models/v2_objects_records_patch_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "values": {}, "web_url": "https://app.attio.com/salarya/person/bf071e1f-6035-429d-b874-d83ea64ea13b"}}`

### Create a record <a name="create"></a>

Creates a new person, company or other record. This endpoint will throw on conflicts of unique attributes. If you would prefer to update records on conflicts, please use the [Assert record endpoint](/rest-api/endpoint-reference/records/assert-a-record) instead.

Required scopes: `record_permission:read-write`, `object_configuration:read`.

**API Endpoint**: `POST /v2/objects/{object}/records`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"values": {}}` |
| `object` | ✓ | The UUID or slug identifying the object the created record should belong to. | `"people"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.create(data={"values": {}}, object="people")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.create(data={"values": {}}, object="people")

```

#### Response

##### Type
[V2ObjectsRecordsCreateResponse](/attio_api_py/types/models/v2_objects_records_create_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "values": {}, "web_url": "https://app.attio.com/salarya/person/bf071e1f-6035-429d-b874-d83ea64ea13b"}}`

### Assert a record <a name="update"></a>

Use this endpoint to create or update people, companies and other records. A matching attribute is used to search for existing records. If a record is found with the same value for the matching attribute, that record will be updated. If no record with the same value for the matching attribute is found, a new record will be created instead. If you would like to avoid matching, please use the [Create record endpoint](/rest-api/endpoint-reference/records/create-a-record).

If the matching attribute is a multiselect attribute, new values will be added and existing values will not be deleted. For any other multiselect attribute, all values will be either created or deleted as necessary to match the list of supplied values.

Required scopes: `record_permission:read-write`, `object_configuration:read`.

**API Endpoint**: `PUT /v2/objects/{object}/records`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"values": {}}` |
| `matching_attribute` | ✓ | The ID or slug of the attribute to use to check if a record already exists. The attribute must be unique. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `object` | ✓ | A UUID or slug to identify the object the record should belong to. | `"people"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.update(
    data={"values": {}},
    matching_attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    object="people",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.update(
    data={"values": {}},
    matching_attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    object="people",
)

```

#### Response

##### Type
[V2ObjectsRecordsUpdateResponse](/attio_api_py/types/models/v2_objects_records_update_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "values": {}, "web_url": "https://app.attio.com/salarya/person/bf071e1f-6035-429d-b874-d83ea64ea13b"}}`

### Update a record (overwrite multiselect values) <a name="update_1"></a>

Use this endpoint to update people, companies, and other records by `record_id`. If the update payload includes multiselect attributes, the values supplied will overwrite/remove the list of values that already exist (if any). Use the `PATCH` endpoint to append multiselect values without removing those that already exist.

Required scopes: `record_permission:read-write`, `object_configuration:read`.

**API Endpoint**: `PUT /v2/objects/{object}/records/{record_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"values": {}}` |
| `object` | ✓ | A UUID or slug of the object the record belongs to. | `"people"` |
| `record_id` | ✓ | A UUID of the record to update. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.records.update_1(
    data={"values": {}},
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.records.update_1(
    data={"values": {}},
    object="people",
    record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Response

##### Type
[V2ObjectsRecordsUpdate1Response](/attio_api_py/types/models/v2_objects_records_update1_response.py)

##### Example
`{"data": {"created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "record_id": "bf071e1f-6035-429d-b874-d83ea64ea13b", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "values": {}, "web_url": "https://app.attio.com/salarya/person/bf071e1f-6035-429d-b874-d83ea64ea13b"}}`
