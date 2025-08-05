import pydantic
import typing
import typing_extensions

from .v2_tasks_patch_body_data_assignees_item_obj0 import (
    V2TasksPatchBodyDataAssigneesItemObj0,
    _SerializerV2TasksPatchBodyDataAssigneesItemObj0,
)
from .v2_tasks_patch_body_data_assignees_item_obj1 import (
    V2TasksPatchBodyDataAssigneesItemObj1,
    _SerializerV2TasksPatchBodyDataAssigneesItemObj1,
)
from .v2_tasks_patch_body_data_linked_records_item_obj0 import (
    V2TasksPatchBodyDataLinkedRecordsItemObj0,
    _SerializerV2TasksPatchBodyDataLinkedRecordsItemObj0,
)
from .v2_tasks_patch_body_data_linked_records_item_obj1 import (
    V2TasksPatchBodyDataLinkedRecordsItemObj1,
    _SerializerV2TasksPatchBodyDataLinkedRecordsItemObj1,
)


class V2TasksPatchBodyData(typing_extensions.TypedDict, total=False):
    """
    V2TasksPatchBodyData
    """

    assignees: typing_extensions.NotRequired[
        typing.List[
            typing.Union[
                V2TasksPatchBodyDataAssigneesItemObj0,
                V2TasksPatchBodyDataAssigneesItemObj1,
            ]
        ]
    ]
    """
    Workspace members assigned to this task.
    """

    deadline_at: typing_extensions.NotRequired[typing.Optional[str]]
    """
    The deadline of the task, in ISO 8601 format.
    """

    is_completed: typing_extensions.NotRequired[bool]
    """
    Whether the task has been completed.
    """

    linked_records: typing_extensions.NotRequired[
        typing.List[
            typing.Union[
                V2TasksPatchBodyDataLinkedRecordsItemObj0,
                V2TasksPatchBodyDataLinkedRecordsItemObj1,
            ]
        ]
    ]
    """
    Records linked to the task. Creating record links within task content text is not possible via the API at present.
    """


class _SerializerV2TasksPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2TasksPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    assignees: typing.Optional[
        typing.List[
            typing.Union[
                _SerializerV2TasksPatchBodyDataAssigneesItemObj0,
                _SerializerV2TasksPatchBodyDataAssigneesItemObj1,
            ]
        ]
    ] = pydantic.Field(alias="assignees", default=None)
    deadline_at: typing.Optional[str] = pydantic.Field(
        alias="deadline_at", default=None
    )
    is_completed: typing.Optional[bool] = pydantic.Field(
        alias="is_completed", default=None
    )
    linked_records: typing.Optional[
        typing.List[
            typing.Union[
                _SerializerV2TasksPatchBodyDataLinkedRecordsItemObj0,
                _SerializerV2TasksPatchBodyDataLinkedRecordsItemObj1,
            ]
        ]
    ] = pydantic.Field(alias="linked_records", default=None)
