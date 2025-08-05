
### List workspace members <a name="list"></a>

Lists all workspace members in the workspace.

Required scopes: `user_management:read`.

**API Endpoint**: `GET /v2/workspace_members`

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.workspace_members.list()

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.workspace_members.list()

```

#### Response

##### Type
[V2WorkspaceMembersListResponse](/attio_api_py/types/models/v2_workspace_members_list_response.py)

##### Example
`{"data": [{"access_level": "member", "avatar_url": "https://lh3.googleusercontent.com/a/ABdFTp7z6OgAW9EqZx78wTqPfWClGCJCZXFjQfBG7rd9=s96-c", "created_at": "2022-11-21T13:22:49.061281000Z", "email_address": "susan.kare@apple.com", "first_name": "Susan", "id": {"workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}, "last_name": "Kare"}]}`

### Get a workspace member <a name="get"></a>

Gets a single workspace member by ID.

Required scopes: `user_management:read`.

**API Endpoint**: `GET /v2/workspace_members/{workspace_member_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `workspace_member_id` | ✓ | A UUID to identify the workspace member. | `"50cf242c-7fa3-4cad-87d0-75b1af71c57b"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.workspace_members.get(
    workspace_member_id="50cf242c-7fa3-4cad-87d0-75b1af71c57b"
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.workspace_members.get(
    workspace_member_id="50cf242c-7fa3-4cad-87d0-75b1af71c57b"
)

```

#### Response

##### Type
[V2WorkspaceMembersGetResponse](/attio_api_py/types/models/v2_workspace_members_get_response.py)

##### Example
`{"data": {"access_level": "member", "avatar_url": "https://lh3.googleusercontent.com/a/ABdFTp7z6OgAW9EqZx78wTqPfWClGCJCZXFjQfBG7rd9=s96-c", "created_at": "2022-11-21T13:22:49.061281000Z", "email_address": "susan.kare@apple.com", "first_name": "Susan", "id": {"workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}, "last_name": "Kare"}}`
