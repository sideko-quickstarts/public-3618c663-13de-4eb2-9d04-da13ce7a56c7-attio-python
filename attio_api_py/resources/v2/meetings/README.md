
### List meetings <a name="list"></a>

Lists all meetings in the workspace using a deterministic sort order.

Required scopes: `meeting:read`, `record_permission:read`.

**API Endpoint**: `GET /v2/meetings`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | A pagination cursor used to fetch the next page of meetings. Responses with more meetings will include a cursor for you to use here. If not provided, the first page will be returned. | `"string"` |
| `ends_from` | ✗ | Use `ends_from` to filter meetings to only those that end after the specified timestamp. `ends_from` is inclusive, meaning that meetings that end at the exact timestamp will be included in results. When evaluating all-day meetings, we filter results from the perspective of a specific timezone (see `timezone` for more information). | `"string"` |
| `limit` | ✗ | The maximum number of meetings to return. Must be between 1 and 200. Defaults to 50. | `50` |
| `linked_object` | ✗ | The object to filter meetings by. Must be a valid object slug or ID. If provided, linked_record_id must also be provided. | `"string"` |
| `linked_record_id` | ✗ | Used to filter meetings to only those values that include a specific linked record. Must be a valid record ID. If provided, linked_object must also be provided. | `"3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a"` |
| `participants` | ✗ | A comma-separated list of emails to filter meetings by. If provided, meetings will be filtered to only include meetings that include at least one of the provided emails as participants. | `"string"` |
| `sort` | ✗ | The order in which to sort the meetings. Defaults to start_asc. | `"start_asc"` |
| `starts_before` | ✗ | Use `starts_before` to filter meetings to only those that start before the specified timestamp. `starts_before` is exclusive, meaning that meetings that start at the exact timestamp will not be included in results. When evaluating all-day meetings, we filter results from the perspective of a specific timezone (see `timezone` for more information). | `"string"` |
| `timezone` | ✗ | The timezone to use when filtering meetings using `ends_from` and `starts_before`. Defaults to UTC. This property has no effect for non-all-day meetings. | `"string"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.meetings.list(limit=50)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.meetings.list(limit=50)

```

#### Response

##### Type
[V2MeetingsListResponse](/attio_api_py/types/models/v2_meetings_list_response.py)

##### Example
`{"data": [{"created_at": "2023-01-01T15:00:00.000000000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "description": "Getting you up to speed with the platform and answering any questions you have.", "end": {"datetime": "2027-11-27T15:00:00.000-04:00", "timezone": "America/New_York"}, "id": {"meeting_id": "cb59ab17-ad15-460c-a126-0715617c0853", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_all_day": False, "linked_records": [{"object_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d", "object_slug": "people", "record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}], "participants": [{"email_address": "person@company.com", "is_organizer": False, "status": "accepted"}], "start": {"datetime": "2027-11-27T14:00:00.000-04:00", "timezone": "America/New_York"}, "title": "Onboarding Session"}], "pagination": {"next_cursor": "string"}}`

### Get a meeting <a name="get"></a>

Get a single meeting by ID.

Required scopes: `meeting:read`, `record_permission:read`.

**API Endpoint**: `GET /v2/meetings/{meeting_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `meeting_id` | ✓ | A UUID which identifies the meeting. | `"cb59ab17-ad15-460c-a126-0715617c0853"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.meetings.get(meeting_id="cb59ab17-ad15-460c-a126-0715617c0853")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.meetings.get(meeting_id="cb59ab17-ad15-460c-a126-0715617c0853")

```

#### Response

##### Type
[V2MeetingsGetResponse](/attio_api_py/types/models/v2_meetings_get_response.py)

##### Example
`{"data": {"created_at": "2023-01-01T15:00:00.000000000Z", "created_by_actor": {"id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b", "type_": "workspace-member"}, "description": "Getting you up to speed with the platform and answering any questions you have.", "end": {"datetime": "2027-11-27T15:00:00.000-04:00", "timezone": "America/New_York"}, "id": {"meeting_id": "cb59ab17-ad15-460c-a126-0715617c0853", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "is_all_day": False, "linked_records": [{"object_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d", "object_slug": "people", "record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d"}], "participants": [{"email_address": "person@company.com", "is_organizer": False, "status": "accepted"}], "start": {"datetime": "2027-11-27T14:00:00.000-04:00", "timezone": "America/New_York"}, "title": "Onboarding Session"}}`
