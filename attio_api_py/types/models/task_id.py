import pydantic


class TaskId(pydantic.BaseModel):
    """
    TaskId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    task_id: str = pydantic.Field(
        alias="task_id",
    )
    """
    The ID of the task.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the task belongs to.
    """
