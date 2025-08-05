
### List statuses <a name="list"></a>

Lists all statuses for a particular status attribute on either an object or a list.

Required scopes: `object_configuration:read`.

**API Endpoint**: `GET /v2/{target}/{identifier}/attributes/{attribute}/statuses`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute you want to list statuses on. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the status attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attribute is on an object or a list. Please note that the company and people objects do not support status attributes at this time. | `"lists"` |
| `show_archived` | ✗ | `true` if you want the results to include archived statuses. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving. | `True` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.statuses.list(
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
res = await client.v2.attributes.statuses.list(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
    show_archived=True,
)

```

#### Response

##### Type
[V2AttributesStatusesListResponse](/attio_api_py/types/models/v2_attributes_statuses_list_response.py)

##### Example
`{"data": [{"celebration_enabled": False, "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "status_id": "11f07f01-c10f-4e05-a522-33e050bc52ee", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "target_time_in_status": "P0Y0M1DT0H0M0S", "title": "In Progress"}]}`

### Update a status <a name="patch"></a>

Update a status on an status attribute on either an object or a list.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `PATCH /v2/{target}/{identifier}/attributes/{attribute}/statuses/{status}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute to update the status on. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `data` | ✓ |  | `{"celebration_enabled": True, "is_archived": False, "target_time_in_status": "P0Y0M1DT0H0M0S", "title": "In Progress"}` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the status attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `status` | ✓ | A UUID or status title to identify the status to update. | `"In Progress"` |
| `target` | ✓ | Whether the attribute is on an object or a list. Please note that company and person objects do not support status attributes at this time. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.statuses.patch(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={
        "celebration_enabled": True,
        "is_archived": False,
        "target_time_in_status": "P0Y0M1DT0H0M0S",
        "title": "In Progress",
    },
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    status="In Progress",
    target="lists",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.attributes.statuses.patch(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={
        "celebration_enabled": True,
        "is_archived": False,
        "target_time_in_status": "P0Y0M1DT0H0M0S",
        "title": "In Progress",
    },
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    status="In Progress",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesStatusesPatchResponse](/attio_api_py/types/models/v2_attributes_statuses_patch_response.py)

##### Example
`{"data": {"celebration_enabled": False, "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "status_id": "11f07f01-c10f-4e05-a522-33e050bc52ee", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "target_time_in_status": "P0Y0M1DT0H0M0S", "title": "In Progress"}}`

### Create a status <a name="create"></a>

Add a new status to a status attribute on either an object or a list.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `POST /v2/{target}/{identifier}/attributes/{attribute}/statuses`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `attribute` | ✓ | A UUID or slug to identify the attribute the status will belong to. | `"41252299-f8c7-4b5e-99c9-4ff8321d2f96"` |
| `data` | ✓ |  | `{"celebration_enabled": True, "target_time_in_status": "P0Y0M1DT0H0M0S", "title": "In Progress"}` |
| `identifier` | ✓ | A UUID or slug to identify the object or list the status attribute belongs to. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |
| `target` | ✓ | Whether the attribute is on an object or a list. Please note that company and person objects do not support status attributes at this time. | `"lists"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.attributes.statuses.create(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={
        "celebration_enabled": True,
        "target_time_in_status": "P0Y0M1DT0H0M0S",
        "title": "In Progress",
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
res = await client.v2.attributes.statuses.create(
    attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
    data={
        "celebration_enabled": True,
        "target_time_in_status": "P0Y0M1DT0H0M0S",
        "title": "In Progress",
    },
    identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    target="lists",
)

```

#### Response

##### Type
[V2AttributesStatusesCreateResponse](/attio_api_py/types/models/v2_attributes_statuses_create_response.py)

##### Example
`{"data": {"celebration_enabled": False, "id": {"attribute_id": "41252299-f8c7-4b5e-99c9-4ff8321d2f96", "object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "status_id": "11f07f01-c10f-4e05-a522-33e050bc52ee", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_archived": False, "target_time_in_status": "P0Y0M1DT0H0M0S", "title": "In Progress"}}`
