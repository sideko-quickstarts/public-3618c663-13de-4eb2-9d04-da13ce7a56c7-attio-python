import pydantic
import typing_extensions


class TaskAssigneesItem(pydantic.BaseModel):
    """
    TaskAssigneesItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    referenced_actor_id: str = pydantic.Field(
        alias="referenced_actor_id",
    )
    """
    The ID of the workspace member actor assigned to this task.
    """
    referenced_actor_type: typing_extensions.Literal[
        "api-token", "app", "system", "workspace-member"
    ] = pydantic.Field(
        alias="referenced_actor_type",
    )
    """
    The type of actor. [Read more information on actor types here](/docs/actors).
    """
