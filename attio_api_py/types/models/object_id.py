import pydantic


class ObjectId(pydantic.BaseModel):
    """
    ObjectId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    A UUID to identify the object.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    A UUID to identify the workspace this object belongs to.
    """
