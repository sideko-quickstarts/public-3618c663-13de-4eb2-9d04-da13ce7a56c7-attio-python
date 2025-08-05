import pydantic


class TaskLinkedRecordsItem(pydantic.BaseModel):
    """
    TaskLinkedRecordsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    target_object_id: str = pydantic.Field(
        alias="target_object_id",
    )
    """
    The ID of the parent object the task refers to. At present, only `people` and `companies` are supported.
    """
    target_record_id: str = pydantic.Field(
        alias="target_record_id",
    )
    """
    The ID of the parent record the task refers to.
    """
