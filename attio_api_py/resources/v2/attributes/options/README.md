
### List select options <a name="list"></a>

Lists all select options for a particular attribute on either an object or a list.

Required scopes: `object_configuration:read`.

**API Endpoint**: `GET /v2/{target}/{identifier}/attributes/{attribute}/options`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute you want to list select options on. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the select attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attribute is on an object or a list. | `"lists"` |
| `show_archived` | ✗ | `true` if you want the results to include archived select options. | `True` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.options.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
    show_archived=True,
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.options.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
    show_archived=True,
)

```

#### Response

##### Type
[V2AttributesOptionsListResponse](/attio_api_py/types/models/v2_attributes_options_list_response.py)

##### Example
`{"data": [{"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "option_id": "08c2c59a-c18e-40c6-8dc4-95415313b2ea", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "title": "Medium"}]}`

### Update a select option <a name="patch"></a>

Updates a select option on an attribute on either an object or a list.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `PATCH /v2/{target}/{identifier}/attributes/{attribute}/options/{option}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the select attribute. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `data` | ✓ |  | `{"is_archived": False, "title": "Medium"}` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the select attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `option` | ✓ | A UUID or select option title to identify the select option you would like to update. | `"Medium"` |
| `target` | ✓ | Whether the attribute is on an object or a list. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.options.patch(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={"is_archived": False, "title": "Medium"},
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    option="Medium",
    target="lists",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.options.patch(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={"is_archived": False, "title": "Medium"},
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    option="Medium",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesOptionsPatchResponse](/attio_api_py/types/models/v2_attributes_options_patch_response.py)

##### Example
`{"data": {"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "option_id": "08c2c59a-c18e-40c6-8dc4-95415313b2ea", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "title": "Medium"}}`

### Create a select option <a name="create"></a>

Adds a select option to a select attribute on an object or a list.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `POST /v2/{target}/{identifier}/attributes/{attribute}/options`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute to create a select option on. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `data` | ✓ |  | `{"title": "Medium"}` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the select attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attribute is on an object or a list. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.options.create(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={"title": "Medium"},
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.options.create(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={"title": "Medium"},
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesOptionsCreateResponse](/attio_api_py/types/models/v2_attributes_options_create_response.py)

##### Example
`{"data": {"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "option_id": "08c2c59a-c18e-40c6-8dc4-95415313b2ea", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "title": "Medium"}}`
