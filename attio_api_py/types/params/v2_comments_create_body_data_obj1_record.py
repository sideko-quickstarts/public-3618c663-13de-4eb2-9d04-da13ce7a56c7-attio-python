import pydantic
import typing_extensions


class V2CommentsCreateBodyDataObj1Record(typing_extensions.TypedDict):
    """
    V2CommentsCreateBodyDataObj1Record
    """

    object: typing_extensions.Required[str]
    """
    If creating a top-level comment on a record, this is the slug or ID of that object.
    """

    record_id: typing_extensions.Required[str]
    """
    If creating a top-level comment on a record, this is the ID of that record.
    """


class _SerializerV2CommentsCreateBodyDataObj1Record(pydantic.BaseModel):
    """
    Serializer for V2CommentsCreateBodyDataObj1Record handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    object: str = pydantic.Field(
        alias="object",
    )
    record_id: str = pydantic.Field(
        alias="record_id",
    )
