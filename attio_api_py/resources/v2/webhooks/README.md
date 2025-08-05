
### Delete a webhook <a name="delete"></a>

Delete a webhook by ID.

Required scopes: `webhook:read-write`.

**API Endpoint**: `DELETE /v2/webhooks/{webhook_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `webhook_id` | ✓ | A UUID identifying the webhook to delete. | `"23e42eaf-323a-41da-b5bb-fd67eebda553"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.webhooks.delete(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.webhooks.delete(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")

```

### List webhooks <a name="list"></a>

Get all of the webhooks in your workspace.

Required scopes: `webhook:read`.

**API Endpoint**: `GET /v2/webhooks`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `limit` | ✗ | The maximum number of results to return, between 10 and 100, defaults to 10. See the [full guide to pagination here](/rest-api/how-to/pagination). | `10` |
| `offset` | ✗ | The number of results to skip over before returning, defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination). | `5` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.webhooks.list(limit=10, offset=5)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.webhooks.list(limit=10, offset=5)

```

#### Response

##### Type
[V2WebhooksListResponse](/attio_api_py/types/models/v2_webhooks_list_response.py)

##### Example
`{"data": [{"created_at": "2023-04-27T13:22:49.061281000Z", "id": {"webhook_id": "23e42eaf-323a-41da-b5bb-fd67eebda553", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "status": "active", "subscriptions": [{"event_type": "note.created", "filter": {"attr_or": [{"field": "string", "operator": "equals", "value": "string"}]}}], "target_url": "https://example.com/webhook"}]}`

### Get a webhook <a name="get"></a>

Get a single webhook.

Required scopes: `webhook:read`.

**API Endpoint**: `GET /v2/webhooks/{webhook_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `webhook_id` | ✓ | A UUID which identifies the webhook. | `"23e42eaf-323a-41da-b5bb-fd67eebda553"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.webhooks.get(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.webhooks.get(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")

```

#### Response

##### Type
[V2WebhooksGetResponse](/attio_api_py/types/models/v2_webhooks_get_response.py)

##### Example
`{"data": {"created_at": "2023-04-27T13:22:49.061281000Z", "id": {"webhook_id": "23e42eaf-323a-41da-b5bb-fd67eebda553", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "status": "active", "subscriptions": [{"event_type": "note.created", "filter": {"attr_or": [{"field": "string", "operator": "equals", "value": "string"}]}}], "target_url": "https://example.com/webhook"}}`

### Update a webhook <a name="patch"></a>

Update a webhook and associated subscriptions.

Required scopes: `webhook:read-write`.

**API Endpoint**: `PATCH /v2/webhooks/{webhook_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"target_url": "https://example.com/webhook"}` |
| `webhook_id` | ✓ | A UUID which identifies the webhook. | `"23e42eaf-323a-41da-b5bb-fd67eebda553"` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.webhooks.patch(
    data={"target_url": "https://example.com/webhook"},
    webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553",
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.webhooks.patch(
    data={"target_url": "https://example.com/webhook"},
    webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553",
)

```

#### Response

##### Type
[V2WebhooksPatchResponse](/attio_api_py/types/models/v2_webhooks_patch_response.py)

##### Example
`{"data": {"created_at": "2023-04-27T13:22:49.061281000Z", "id": {"webhook_id": "23e42eaf-323a-41da-b5bb-fd67eebda553", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "status": "active", "subscriptions": [{"event_type": "note.created", "filter": {"attr_or": [{"field": "string", "operator": "equals", "value": "string"}]}}], "target_url": "https://example.com/webhook"}}`

### Create a webhook <a name="create"></a>

Create a webhook and associated subscriptions.

Required scopes: `webhook:read-write`.

**API Endpoint**: `POST /v2/webhooks`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{"subscriptions": [{"event_type": "note.created", "filter": {"attr_or": [{"field": "string", "operator": "equals", "value": "string"}]}}], "target_url": "https://example.com/webhook"}` |

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.webhooks.create(
    data={
        "subscriptions": [
            {
                "event_type": "note.created",
                "filter": {
                    "attr_or": [
                        {"field": "string", "operator": "equals", "value": "string"}
                    ]
                },
            }
        ],
        "target_url": "https://example.com/webhook",
    }
)

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.webhooks.create(
    data={
        "subscriptions": [
            {
                "event_type": "note.created",
                "filter": {
                    "attr_or": [
                        {"field": "string", "operator": "equals", "value": "string"}
                    ]
                },
            }
        ],
        "target_url": "https://example.com/webhook",
    }
)

```

#### Response

##### Type
[V2WebhooksCreateResponse](/attio_api_py/types/models/v2_webhooks_create_response.py)

##### Example
`{"data": {"created_at": "2023-04-27T13:22:49.061281000Z", "id": {"webhook_id": "23e42eaf-323a-41da-b5bb-fd67eebda553", "workspace_id": "14beef7a-99f7-4534-a87e-70b564330a4c"}, "secret": "ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb", "status": "active", "subscriptions": [{"event_type": "note.created", "filter": {"attr_or": [{"field": "string", "operator": "equals", "value": "string"}]}}], "target_url": "https://example.com/webhook"}}`
