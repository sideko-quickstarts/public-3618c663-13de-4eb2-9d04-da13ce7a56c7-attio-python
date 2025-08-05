from attio_api_py.core import AsyncBaseClient, SyncBaseClient
from attio_api_py.resources.v2.attributes import AsyncAttributesClient, AttributesClient
from attio_api_py.resources.v2.comments import AsyncCommentsClient, CommentsClient
from attio_api_py.resources.v2.lists import AsyncListsClient, ListsClient
from attio_api_py.resources.v2.meetings import AsyncMeetingsClient, MeetingsClient
from attio_api_py.resources.v2.notes import AsyncNotesClient, NotesClient
from attio_api_py.resources.v2.objects import AsyncObjectsClient, ObjectsClient
from attio_api_py.resources.v2.self import AsyncSelfClient, SelfClient
from attio_api_py.resources.v2.tasks import AsyncTasksClient, TasksClient
from attio_api_py.resources.v2.threads import AsyncThreadsClient, ThreadsClient
from attio_api_py.resources.v2.webhooks import AsyncWebhooksClient, WebhooksClient
from attio_api_py.resources.v2.workspace_members import (
    AsyncWorkspaceMembersClient,
    WorkspaceMembersClient,
)


class V2Client:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.comments = CommentsClient(base_client=self._base_client)
        self.lists = ListsClient(base_client=self._base_client)
        self.notes = NotesClient(base_client=self._base_client)
        self.objects = ObjectsClient(base_client=self._base_client)
        self.tasks = TasksClient(base_client=self._base_client)
        self.webhooks = WebhooksClient(base_client=self._base_client)
        self.meetings = MeetingsClient(base_client=self._base_client)
        self.self = SelfClient(base_client=self._base_client)
        self.threads = ThreadsClient(base_client=self._base_client)
        self.workspace_members = WorkspaceMembersClient(base_client=self._base_client)
        self.attributes = AttributesClient(base_client=self._base_client)


class AsyncV2Client:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.comments = AsyncCommentsClient(base_client=self._base_client)
        self.lists = AsyncListsClient(base_client=self._base_client)
        self.notes = AsyncNotesClient(base_client=self._base_client)
        self.objects = AsyncObjectsClient(base_client=self._base_client)
        self.tasks = AsyncTasksClient(base_client=self._base_client)
        self.webhooks = AsyncWebhooksClient(base_client=self._base_client)
        self.meetings = AsyncMeetingsClient(base_client=self._base_client)
        self.self = AsyncSelfClient(base_client=self._base_client)
        self.threads = AsyncThreadsClient(base_client=self._base_client)
        self.workspace_members = AsyncWorkspaceMembersClient(
            base_client=self._base_client
        )
        self.attributes = AsyncAttributesClient(base_client=self._base_client)
