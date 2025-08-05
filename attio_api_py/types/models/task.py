import pydantic
import typing

from .task_assignees_item import TaskAssigneesItem
from .task_created_by_actor import TaskCreatedByActor
from .task_id import TaskId
from .task_linked_records_item import TaskLinkedRecordsItem


class Task(pydantic.BaseModel):
    """
    Task
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    assignees: typing.List[TaskAssigneesItem] = pydantic.Field(
        alias="assignees",
    )
    """
    Workspace members assigned to this task.
    """
    content_plaintext: str = pydantic.Field(
        alias="content_plaintext",
    )
    """
    The plaintext representation of the task content. Inline linked records will appear as "@record name" and are returned in the `linked_records` property.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the task was created.
    """
    created_by_actor: TaskCreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this task.
    """
    deadline_at: typing.Optional[str] = pydantic.Field(
        alias="deadline_at",
    )
    """
    The deadline date of the task. Returned as an ISO 8601 timestamp.
    """
    id: TaskId = pydantic.Field(
        alias="id",
    )
    is_completed: bool = pydantic.Field(
        alias="is_completed",
    )
    """
    Whether the task has been completed.
    """
    linked_records: typing.List[TaskLinkedRecordsItem] = pydantic.Field(
        alias="linked_records",
    )
    """
    Records linked to the task. Creating record links within task content text is not possible via the API at present.
    """
