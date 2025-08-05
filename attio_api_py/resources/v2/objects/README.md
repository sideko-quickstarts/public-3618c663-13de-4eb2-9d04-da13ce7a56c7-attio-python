
### List objects <a name="list"></a>

Lists all system-defined and user-defined objects in your workspace.

Required scopes: `object_configuration:read`.

**API Endpoint**: `GET /v2/objects`

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.list()

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.list()

```

#### Response

##### Type
[V2ObjectsListResponse](/attio_api_py/types/models/v2_objects_list_response.py)

##### Example
`{"data": [{"api_slug": "people", "created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "plural_noun": "People", "singular_noun": "Person"}]}`

### Get an object <a name="get"></a>

Gets a single object by its `object_id` or slug.

Required scopes: `object_configuration:read`.

**API Endpoint**: `GET /v2/objects/{object}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `object` | ✓ | A UUID or slug to identify the object. | `"people"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.get(object="people")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.get(object="people")

```

#### Response

##### Type
[V2ObjectsGetResponse](/attio_api_py/types/models/v2_objects_get_response.py)

##### Example
`{"data": {"api_slug": "people", "created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "plural_noun": "People", "singular_noun": "Person"}}`

### Update an object <a name="patch"></a>

Updates a single object. The object to be updated is identified by its `object_id`.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `PATCH /v2/objects/{object}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"api_slug": "people", "plural_noun": "People", "singular_noun": "Person"}` |
| `object` | ✓ | A UUID or slug to identify the object. | `"people"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.patch(
    data={"api_slug": "people", "plural_noun": "People", "singular_noun": "Person"},
    object="people",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.patch(
    data={"api_slug": "people", "plural_noun": "People", "singular_noun": "Person"},
    object="people",
)

```

#### Response

##### Type
[V2ObjectsPatchResponse](/attio_api_py/types/models/v2_objects_patch_response.py)

##### Example
`{"data": {"api_slug": "people", "created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "plural_noun": "People", "singular_noun": "Person"}}`

### Create an object <a name="create"></a>

Creates a new custom object in your workspace.

Required scopes: `object_configuration:read-write`.

**API Endpoint**: `POST /v2/objects`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"api_slug": "people", "plural_noun": "People", "singular_noun": "Person"}` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.objects.create(
    data={"api_slug": "people", "plural_noun": "People", "singular_noun": "Person"}
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.objects.create(
    data={"api_slug": "people", "plural_noun": "People", "singular_noun": "Person"}
)

```

#### Response

##### Type
[V2ObjectsCreateResponse](/attio_api_py/types/models/v2_objects_create_response.py)

##### Example
`{"data": {"api_slug": "people", "created_at": "2022-11-21T13:22:49.061281000Z", "id": {"object_id": "97052eb9-e65e-443f-a297-f2d9a4a7f795", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "plural_noun": "People", "singular_noun": "Person"}}`
