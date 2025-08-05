import pydantic


class V2ObjectsRecordsQueryCreateResponseDataItemId(pydantic.BaseModel):
    """
    V2ObjectsRecordsQueryCreateResponseDataItemId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    A UUID identifying the object this record belongs to.
    """
    record_id: str = pydantic.Field(
        alias="record_id",
    )
    """
    A UUID identifying this record.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    A UUID identifying the workspace this record belongs to.
    """
