
### List all lists <a name="list"></a>

List all lists that your access token has access to. lists are returned in the order that they are sorted in the sidebar.

Required scopes: `list_configuration:read`.

**API Endpoint**: `GET /v2/lists`

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.list()

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.list()

```

#### Response

##### Type
[V2ListsListResponse](/attio_api_py/types/models/v2_lists_list_response.py)

##### Example
`{"data": [{"api_slug": "hiring-engineering", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "name": "Hiring Engineering", "parent_object": ["people"], "workspace_access": "read-and-write", "workspace_member_access": [{"level": "read-and-write", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}]}]}`

### Get a list <a name="get"></a>

Gets a single list in your workspace that your access token has access to.

Required scopes: `list_configuration:read`.

**API Endpoint**: `GET /v2/lists/{list}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `list` | ✓ | A UUID or slug to identify the list. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.get(list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.get(list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0")

```

#### Response

##### Type
[V2ListsGetResponse](/attio_api_py/types/models/v2_lists_get_response.py)

##### Example
`{"data": {"api_slug": "hiring-engineering", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "name": "Hiring Engineering", "parent_object": ["people"], "workspace_access": "read-and-write", "workspace_member_access": [{"level": "read-and-write", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}]}}`

### Update a list <a name="patch"></a>

Updates an existing list. Permissions for the list are controlled with the `workspace_access` and `workspace_member_access` parameters. Please note that lists must have either `workspace_access` set to `"full-access"` or one or more element of `workspace_member_access` with a `"full-access"` level. It is also possible to receive a `403` billing error if your workspace is not on a plan that supports either advanced workspace or workspace member level access for lists. Changing the parent object of a list is not possible through the API as it can have unintended side-effects that should be considered carefully. If you wish to carry out a parent object change you should do so through the UI.

Required scopes: `list_configuration:read-write`.

**API Endpoint**: `PATCH /v2/lists/{list}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"api_slug": "enterprise_sales", "name": "Enterprise Sales", "workspace_access": "read-and-write"}` |
| `list` | ✓ | A UUID or slug to identify the list to update. | `"33ebdbe9-e529-47c9-b894-0ba25e9c15c0"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.patch(
    data={
        "api_slug": "enterprise_sales",
        "name": "Enterprise Sales",
        "workspace_access": "read-and-write",
    },
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.patch(
    data={
        "api_slug": "enterprise_sales",
        "name": "Enterprise Sales",
        "workspace_access": "read-and-write",
    },
    list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
)

```

#### Response

##### Type
[V2ListsPatchResponse](/attio_api_py/types/models/v2_lists_patch_response.py)

##### Example
`{"data": {"api_slug": "hiring-engineering", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "name": "Hiring Engineering", "parent_object": ["people"], "workspace_access": "read-and-write", "workspace_member_access": [{"level": "read-and-write", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}]}}`

### Create a list <a name="create"></a>

Creates a new list.

Once you have your list, add attributes to it using the [Create attribute](/rest-api/endpoint-reference/attributes/create-an-attribute) API, and add records to it using the [Add records to list](/rest-api/endpoint-reference/entries/create-an-entry-add-record-to-list) API. 

New lists must specify which records can be added with the `parent_object` parameter which accepts either an object slug or an object ID. Permissions for the list are controlled with the `workspace_access` and `workspace_member_access` parameters.

Please note that new lists must have either `workspace_access` set to `"full-access"` or one or more element of `workspace_member_access` with a `"full-access"` level. It is also possible to receive a `403` billing error if your workspace is not on a plan that supports either advanced workspace or workspace member-level access for lists.

Required scopes: `list_configuration:read-write`.

**API Endpoint**: `POST /v2/lists`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"api_slug": "enterprise_sales", "name": "Enterprise Sales", "parent_object": "people", "workspace_access": "read-and-write", "workspace_member_access": [{"level": "read-and-write", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}]}` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.lists.create(
    data={
        "api_slug": "enterprise_sales",
        "name": "Enterprise Sales",
        "parent_object": "people",
        "workspace_access": "read-and-write",
        "workspace_member_access": [
            {
                "level": "read-and-write",
                "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
            }
        ],
    }
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.lists.create(
    data={
        "api_slug": "enterprise_sales",
        "name": "Enterprise Sales",
        "parent_object": "people",
        "workspace_access": "read-and-write",
        "workspace_member_access": [
            {
                "level": "read-and-write",
                "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
            }
        ],
    }
)

```

#### Response

##### Type
[V2ListsCreateResponse](/attio_api_py/types/models/v2_lists_create_response.py)

##### Example
`{"data": {"api_slug": "hiring-engineering", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"list_id": "33ebdbe9-e529-47c9-b894-0ba25e9c15c0", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "name": "Hiring Engineering", "parent_object": ["people"], "workspace_access": "read-and-write", "workspace_member_access": [{"level": "read-and-write", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}]}}`
