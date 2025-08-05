
### Delete a note <a name="delete"></a>

Delete a single note by ID.

Required scopes: `note:read-write`.

**API Endpoint**: `DELETE /v2/notes/{note_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `note_id` | ✓ | A UUID which identifies the note to delete. | `"ff3f3bd4-40f4-4f80-8187-cd02385af424"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.notes.delete(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.notes.delete(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")

```

### List notes <a name="list"></a>

List notes for all records or for a specific record.

Required scopes: `note:read`, `object_configuration:read`, `record_permission:read`.

**API Endpoint**: `GET /v2/notes`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `limit` | ✗ | The maximum number of results to return. The default is `10` and the maximum is `50`. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `offset` | ✗ | The number of results to skip over before returning. The default is `0`. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |
| `parent_object` | ✗ | The slug or ID of the parent object the notes belong to. | `"people"` |
| `parent_record_id` | ✗ | The ID of the parent record the notes belong to. | `"891dcbfc-9141-415d-9b2a-2238a6cc012d"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.notes.list(
    limit=10,
    offset=5,
    parent_object="people",
    parent_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.notes.list(
    limit=10,
    offset=5,
    parent_object="people",
    parent_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
)

```

#### Response

##### Type
[V2NotesListResponse](/attio_api_py/types/models/v2_notes_list_response.py)

##### Example
`{"data": [{"content_markdown": "# Introduction\nDate and time of the call\nParticipants\nPurpose of the call\n\n## Customer Background\n- Company overview (industry, size, location)\n- Key business challenges\n- Current software solutions (if any) and pain points", "content_plaintext": "Introduction\nDate and time of the call\nParticipants\nPurpose of the call\nCustomer Background\nCompany overview (industry, size, location)\nKey business challenges\nCurrent software solutions (if any) and pain points", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"note_id": "ff3f3bd4-40f4-4f80-8187-cd02385af424", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d", "tags": [{"type_": "workspace-member", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}, {"type_": "workspace-member", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}], "title": "Initial Prospecting Call Summary"}]}`

### Get a note <a name="get"></a>

Get a single note by ID.

Required scopes: `note:read`, `object_configuration:read`, `record_permission:read`.

**API Endpoint**: `GET /v2/notes/{note_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `note_id` | ✓ | A UUID which identifies the note. | `"ff3f3bd4-40f4-4f80-8187-cd02385af424"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.notes.get(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.notes.get(note_id="ff3f3bd4-40f4-4f80-8187-cd02385af424")

```

#### Response

##### Type
[V2NotesGetResponse](/attio_api_py/types/models/v2_notes_get_response.py)

##### Example
`{"data": {"content_markdown": "# Introduction\nDate and time of the call\nParticipants\nPurpose of the call\n\n## Customer Background\n- Company overview (industry, size, location)\n- Key business challenges\n- Current software solutions (if any) and pain points", "content_plaintext": "Introduction\nDate and time of the call\nParticipants\nPurpose of the call\nCustomer Background\nCompany overview (industry, size, location)\nKey business challenges\nCurrent software solutions (if any) and pain points", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"note_id": "ff3f3bd4-40f4-4f80-8187-cd02385af424", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d", "tags": [{"type_": "workspace-member", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}, {"type_": "workspace-member", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}], "title": "Initial Prospecting Call Summary"}}`

### Create a note <a name="create"></a>

Creates a new note for a given record.

Required scopes: `note:read-write`, `object_configuration:read`, `record_permission:read`.

**API Endpoint**: `POST /v2/notes`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"content": "# Meeting Recap: Q4 Planning\n\n**Date:** 2023-10-26\n**Attendees:** Alex, Jamie, Casey\n\n## Key Discussion Points\n\n- Reviewed Q3 performance metrics.\n- Brainstormed key initiatives for Q4.\n- Discussed budget allocation for ==Project Phoenix==.\n\n## Action Items\n\n1. Alex to finalize Q4 roadmap by EOD Friday.\n2. Jamie to schedule follow-up with [Marketing Team](https://app.attio.com/teams/marketing).\n3. Casey to draft initial budget for ~~Project Chimera~~ (now deferred).\n\n*Next steps: Review draft roadmap next week.*", "created_at": "2023-01-01T15:00:00.000000000Z", "format": "markdown", "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d", "title": "Initial Prospecting Call Summary"}` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.notes.create(
    data={
        "content": "# Meeting Recap: Q4 Planning\n\n**Date:** 2023-10-26\n**Attendees:** Alex, Jamie, Casey\n\n## Key Discussion Points\n\n- Reviewed Q3 performance metrics.\n- Brainstormed key initiatives for Q4.\n- Discussed budget allocation for ==Project Phoenix==.\n\n## Action Items\n\n1. Alex to finalize Q4 roadmap by EOD Friday.\n2. Jamie to schedule follow-up with [Marketing Team](https://app.attio.com/teams/marketing).\n3. Casey to draft initial budget for ~~Project Chimera~~ (now deferred).\n\n*Next steps: Review draft roadmap next week.*",
        "created_at": "2023-01-01T15:00:00.000000000Z",
        "format": "markdown",
        "parent_object": "people",
        "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
        "title": "Initial Prospecting Call Summary",
    }
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.notes.create(
    data={
        "content": "# Meeting Recap: Q4 Planning\n\n**Date:** 2023-10-26\n**Attendees:** Alex, Jamie, Casey\n\n## Key Discussion Points\n\n- Reviewed Q3 performance metrics.\n- Brainstormed key initiatives for Q4.\n- Discussed budget allocation for ==Project Phoenix==.\n\n## Action Items\n\n1. Alex to finalize Q4 roadmap by EOD Friday.\n2. Jamie to schedule follow-up with [Marketing Team](https://app.attio.com/teams/marketing).\n3. Casey to draft initial budget for ~~Project Chimera~~ (now deferred).\n\n*Next steps: Review draft roadmap next week.*",
        "created_at": "2023-01-01T15:00:00.000000000Z",
        "format": "markdown",
        "parent_object": "people",
        "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
        "title": "Initial Prospecting Call Summary",
    }
)

```

#### Response

##### Type
[V2NotesCreateResponse](/attio_api_py/types/models/v2_notes_create_response.py)

##### Example
`{"data": {"content_markdown": "# Introduction\nDate and time of the call\nParticipants\nPurpose of the call\n\n## Customer Background\n- Company overview (industry, size, location)\n- Key business challenges\n- Current software solutions (if any) and pain points", "content_plaintext": "Introduction\nDate and time of the call\nParticipants\nPurpose of the call\nCustomer Background\nCompany overview (industry, size, location)\nKey business challenges\nCurrent software solutions (if any) and pain points", "created_at": "2022-11-21T13:22:49.061281000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "id": {"note_id": "ff3f3bd4-40f4-4f80-8187-cd02385af424", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "parent_object": "people", "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d", "tags": [{"type_": "workspace-member", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}, {"type_": "workspace-member", "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b"}], "title": "Initial Prospecting Call Summary"}}`
