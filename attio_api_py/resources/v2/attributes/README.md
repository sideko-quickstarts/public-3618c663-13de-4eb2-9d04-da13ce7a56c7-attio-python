
### List attributes <a name="list"></a>

Lists all attributes defined on a specific object or list. Attributes are returned in the order that they are sorted by in the UI.

Required scopes: `object_configuration:read`.

**API Endpoint**: `GET /v2/{target}/{identifier}/attributes`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `identifier` | ✓ | A UUID or slug to identify the object or list the attributes belong to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attributes are on an object or a list. | `"lists"` |
| `limit` | ✗ | The maximum number of results to return. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `offset` | ✗ | The number of results to skip over before returning. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |
| `show_archived` | ✗ | Whether archived attributes should be included in the results. See the [full guide to archiving here](/docs/archiving-vs-deleting). | `True` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.list(
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
    limit=10,
    offset=5,
    show_archived=True,
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.list(
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
    limit=10,
    offset=5,
    show_archived=True,
)

```

#### Response

##### Type
[V2AttributesListResponse](/attio_api_py/types/models/v2_attributes_list_response.py)

##### Example
`{"data": [{"api_slug": "my-rating", "config": {"currency": {"default_currency_code": "USD", "display_type": "code"}, "record_reference": {"allowed_object_ids": ["97052eb9-e65e-443f-a297-f2d9a4a7f795"]}}, "created_at": "2022-11-21T13:22:49.061281000Z", "default_value": {"template": "current-user", "type_": "dynamic"}, "description": "A rating attribute", "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "is_default_value_enabled": True, "is_multiselect": True, "is_required": True, "is_system_attribute": True, "is_unique": True, "is_writable": True, "relationship": {"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}}, "title": "Rating", "type_": "text"}]}`

### Get an attribute <a name="get"></a>

Gets information about a single attribute on either an object or a list.

Required scopes: `object_configuration:read`.

**API Endpoint**: `GET /v2/{target}/{identifier}/attributes/{attribute}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attribute is on an object or a list. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.get(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.get(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesGetResponse](/attio_api_py/types/models/v2_attributes_get_response.py)

##### Example
`{"data": {"api_slug": "my-rating", "config": {"currency": {"default_currency_code": "USD", "display_type": "code"}, "record_reference": {"allowed_object_ids": ["97052eb9-e65e-443f-a297-f2d9a4a7f795"]}}, "created_at": "2022-11-21T13:22:49.061281000Z", "default_value": {"template": "current-user", "type_": "dynamic"}, "description": "A rating attribute", "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "is_default_value_enabled": True, "is_multiselect": True, "is_required": True, "is_system_attribute": True, "is_unique": True, "is_writable": True, "relationship": {"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}}, "title": "Rating", "type_": "text"}}`

### Update an attribute <a name="patch"></a>

Updates a single attribute on a given object or list.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `PATCH /v2/{target}/{identifier}/attributes/{attribute}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `data` | ✓ |  | `{"api_slug": "my-attribute", "default_value": {"template": "current-user", "type_": "dynamic"}, "description": "Lorem ipsum", "is_archived": False, "is_required": True, "is_unique": True, "title": "Your Attribute"}` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attribute is on an object or a list. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.patch(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={
        "api_slug": "my-attribute",
        "default_value": {"template": "current-user", "type_": "dynamic"},
        "description": "Lorem ipsum",
        "is_archived": False,
        "is_required": True,
        "is_unique": True,
        "title": "Your Attribute",
    },
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.patch(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={
        "api_slug": "my-attribute",
        "default_value": {"template": "current-user", "type_": "dynamic"},
        "description": "Lorem ipsum",
        "is_archived": False,
        "is_required": True,
        "is_unique": True,
        "title": "Your Attribute",
    },
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesPatchResponse](/attio_api_py/types/models/v2_attributes_patch_response.py)

##### Example
`{"data": {"api_slug": "my-rating", "config": {"currency": {"default_currency_code": "USD", "display_type": "code"}, "record_reference": {"allowed_object_ids": ["97052eb9-e65e-443f-a297-f2d9a4a7f795"]}}, "created_at": "2022-11-21T13:22:49.061281000Z", "default_value": {"template": "current-user", "type_": "dynamic"}, "description": "A rating attribute", "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "is_default_value_enabled": True, "is_multiselect": True, "is_required": True, "is_system_attribute": True, "is_unique": True, "is_writable": True, "relationship": {"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}}, "title": "Rating", "type_": "text"}}`

### Create an attribute <a name="create"></a>

Creates a new attribute on either an object or a list.

To create an attribute on an object, you must also have the `object_configuration:read-write` scope.

To create an attribute on a list, you must also have the `list_configuration:read-write` scope.

**API Endpoint**: `POST /v2/{target}/{identifier}/attributes`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"api_slug": "my-attribute", "config": {}, "default_value": {"template": "current-user", "type_": "dynamic"}, "description": "Lorem ipsum", "is_multiselect": True, "is_required": True, "is_unique": True, "title": "Your Attribute", "type_": "text"}` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the attribute belongs to. | `"97052eb9-e65e-443f-a297-f2d9a4a7f795"` |
| `target` | ✓ | Whether the attribute is to be created on an object or a list. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.create(
    data={
        "api_slug": "my-attribute",
        "config": {},
        "default_value": {"template": "current-user", "type_": "dynamic"},
        "description": "Lorem ipsum",
        "is_multiselect": True,
        "is_required": True,
        "is_unique": True,
        "title": "Your Attribute",
        "type_": "text",
    },
    identifier="97052eb9-e65e-443f-a297-f2d9a4a7f795",
    target="lists",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.create(
    data={
        "api_slug": "my-attribute",
        "config": {},
        "default_value": {"template": "current-user", "type_": "dynamic"},
        "description": "Lorem ipsum",
        "is_multiselect": True,
        "is_required": True,
        "is_unique": True,
        "title": "Your Attribute",
        "type_": "text",
    },
    identifier="97052eb9-e65e-443f-a297-f2d9a4a7f795",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesCreateResponse](/attio_api_py/types/models/v2_attributes_create_response.py)

##### Example
`{"data": {"api_slug": "my-rating", "config": {"currency": {"default_currency_code": "USD", "display_type": "code"}, "record_reference": {"allowed_object_ids": ["97052eb9-e65e-443f-a297-f2d9a4a7f795"]}}, "created_at": "2022-11-21T13:22:49.061281000Z", "default_value": {"template": "current-user", "type_": "dynamic"}, "description": "A rating attribute", "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "is_default_value_enabled": True, "is_multiselect": True, "is_required": True, "is_system_attribute": True, "is_unique": True, "is_writable": True, "relationship": {"id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}}, "title": "Rating", "type_": "text"}}`
