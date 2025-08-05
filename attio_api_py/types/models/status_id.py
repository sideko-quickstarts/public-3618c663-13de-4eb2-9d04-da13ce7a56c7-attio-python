import pydantic


class StatusId(pydantic.BaseModel):
    """
    StatusId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attribute_id: str = pydantic.Field(
        alias="attribute_id",
    )
    """
    The ID of the attribute
    """
    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    The ID of the object
    """
    status_id: str = pydantic.Field(
        alias="status_id",
    )
    """
    The ID of the status
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace
    """
