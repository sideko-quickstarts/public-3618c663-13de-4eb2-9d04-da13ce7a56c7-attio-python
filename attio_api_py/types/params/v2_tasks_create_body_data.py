import pydantic
import typing
import typing_extensions

from .v2_tasks_create_body_data_assignees_item_obj0 import (
    V2TasksCreateBodyDataAssigneesItemObj0,
    _SerializerV2TasksCreateBodyDataAssigneesItemObj0,
)
from .v2_tasks_create_body_data_assignees_item_obj1 import (
    V2TasksCreateBodyDataAssigneesItemObj1,
    _SerializerV2TasksCreateBodyDataAssigneesItemObj1,
)
from .v2_tasks_create_body_data_linked_records_item_obj0 import (
    V2TasksCreateBodyDataLinkedRecordsItemObj0,
    _SerializerV2TasksCreateBodyDataLinkedRecordsItemObj0,
)
from .v2_tasks_create_body_data_linked_records_item_obj1 import (
    V2TasksCreateBodyDataLinkedRecordsItemObj1,
    _SerializerV2TasksCreateBodyDataLinkedRecordsItemObj1,
)


class V2TasksCreateBodyData(typing_extensions.TypedDict):
    """
    V2TasksCreateBodyData
    """

    assignees: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2TasksCreateBodyDataAssigneesItemObj0,
                V2TasksCreateBodyDataAssigneesItemObj1,
            ]
        ]
    ]
    """
    Workspace members assigned to this task.
    """

    content: typing_extensions.Required[str]
    """
    The text content of the task, in the format specified by the `format` property.
    """

    deadline_at: typing_extensions.Required[typing.Optional[str]]
    """
    The deadline of the task, in ISO 8601 format.
    """

    format: typing_extensions.Required[typing_extensions.Literal["plaintext"]]
    """
    The format of the task content to be created. Rich text formatting, links and @references are not supported.
    """

    is_completed: typing_extensions.Required[bool]
    """
    Whether the task has been completed.
    """

    linked_records: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2TasksCreateBodyDataLinkedRecordsItemObj0,
                V2TasksCreateBodyDataLinkedRecordsItemObj1,
            ]
        ]
    ]
    """
    Records linked to the task. Creating record links within task content text is not possible via the API at present.
    """


class _SerializerV2TasksCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2TasksCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    assignees: typing.List[
        typing.Union[
            _SerializerV2TasksCreateBodyDataAssigneesItemObj0,
            _SerializerV2TasksCreateBodyDataAssigneesItemObj1,
        ]
    ] = pydantic.Field(
        alias="assignees",
    )
    content: str = pydantic.Field(
        alias="content",
    )
    deadline_at: typing.Optional[str] = pydantic.Field(
        alias="deadline_at",
    )
    format: typing_extensions.Literal["plaintext"] = pydantic.Field(
        alias="format",
    )
    is_completed: bool = pydantic.Field(
        alias="is_completed",
    )
    linked_records: typing.List[
        typing.Union[
            _SerializerV2TasksCreateBodyDataLinkedRecordsItemObj0,
            _SerializerV2TasksCreateBodyDataLinkedRecordsItemObj1,
        ]
    ] = pydantic.Field(
        alias="linked_records",
    )
