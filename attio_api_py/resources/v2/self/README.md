
### Identify <a name="list"></a>

Identify the current access token, the workspace it is linked to, and any permissions it has.

**API Endpoint**: `GET /v2/self`

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
res = client.v2.self.list()

```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
res = await client.v2.self.list()

```
