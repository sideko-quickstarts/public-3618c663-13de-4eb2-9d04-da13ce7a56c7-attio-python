import pydantic


class AttributeRelationshipId(pydantic.BaseModel):
    """
    AttributeRelationshipId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attribute_id: str = pydantic.Field(
        alias="attribute_id",
    )
    """
    A UUID to identify this attribute.
    """
    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    A UUID to identify the object or list that this attribute belongs to
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    A UUID representing the workspace this attribute belongs to.
    """
