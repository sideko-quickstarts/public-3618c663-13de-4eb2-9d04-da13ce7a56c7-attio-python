import pydantic
import typing_extensions


class V2TasksCreateBodyDataAssigneesItemObj0(typing_extensions.TypedDict):
    """
    V2TasksCreateBodyDataAssigneesItemObj0
    """

    referenced_actor_id: typing_extensions.Required[str]
    """
    The ID of the actor assigned to this task.
    """

    referenced_actor_type: typing_extensions.Required[
        typing_extensions.Literal["workspace-member"]
    ]
    """
    The actor type of the task assignee. Only `workspace-member` actors can be assigned to tasks. [Read more information on actor types here](/docs/actors).
    """


class _SerializerV2TasksCreateBodyDataAssigneesItemObj0(pydantic.BaseModel):
    """
    Serializer for V2TasksCreateBodyDataAssigneesItemObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    referenced_actor_id: str = pydantic.Field(
        alias="referenced_actor_id",
    )
    referenced_actor_type: typing_extensions.Literal["workspace-member"] = (
        pydantic.Field(
            alias="referenced_actor_type",
        )
    )
