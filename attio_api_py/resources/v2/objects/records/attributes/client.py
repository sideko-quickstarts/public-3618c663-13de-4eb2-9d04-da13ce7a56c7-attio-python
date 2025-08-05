from attio_api_py.core import AsyncBaseClient, SyncBaseClient
from attio_api_py.resources.v2.objects.records.attributes.values import (
    AsyncValuesClient,
    ValuesClient,
)


class AttributesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.values = ValuesClient(base_client=self._base_client)


class AsyncAttributesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.values = AsyncValuesClient(base_client=self._base_client)
