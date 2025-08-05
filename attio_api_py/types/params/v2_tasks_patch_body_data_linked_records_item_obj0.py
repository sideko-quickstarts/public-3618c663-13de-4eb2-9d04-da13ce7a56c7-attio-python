import pydantic
import typing_extensions


class V2TasksPatchBodyDataLinkedRecordsItemObj0(typing_extensions.TypedDict):
    """
    V2TasksPatchBodyDataLinkedRecordsItemObj0
    """

    target_object: typing_extensions.Required[str]
    """
    The ID or slug of the parent object the tasks refers to. This can reference both standard and custom objects.`
    """

    target_record_id: typing_extensions.Required[str]
    """
    The ID of the parent record the task refers to.
    """


class _SerializerV2TasksPatchBodyDataLinkedRecordsItemObj0(pydantic.BaseModel):
    """
    Serializer for V2TasksPatchBodyDataLinkedRecordsItemObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    target_object: str = pydantic.Field(
        alias="target_object",
    )
    target_record_id: str = pydantic.Field(
        alias="target_record_id",
    )
