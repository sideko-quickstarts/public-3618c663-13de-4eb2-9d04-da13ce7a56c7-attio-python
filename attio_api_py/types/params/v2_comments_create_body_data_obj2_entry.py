import pydantic
import typing_extensions


class V2CommentsCreateBodyDataObj2Entry(typing_extensions.TypedDict):
    """
    V2CommentsCreateBodyDataObj2Entry
    """

    entry_id: typing_extensions.Required[str]
    """
    If creating a top-level comment on a list entry, this is the ID of that entry.
    """

    list_: typing_extensions.Required[str]
    """
    If creating a top-level comment on a list entry, this is the slug or ID of that list.
    """


class _SerializerV2CommentsCreateBodyDataObj2Entry(pydantic.BaseModel):
    """
    Serializer for V2CommentsCreateBodyDataObj2Entry handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    entry_id: str = pydantic.Field(
        alias="entry_id",
    )
    list_: str = pydantic.Field(
        alias="list",
    )
