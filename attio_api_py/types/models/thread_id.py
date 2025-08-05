import pydantic


class ThreadId(pydantic.BaseModel):
    """
    ThreadId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    thread_id: str = pydantic.Field(
        alias="thread_id",
    )
    """
    The ID of the thread.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the thread belongs to.
    """
