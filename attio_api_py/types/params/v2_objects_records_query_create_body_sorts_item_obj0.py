import pydantic
import typing
import typing_extensions


class V2ObjectsRecordsQueryCreateBodySortsItemObj0(typing_extensions.TypedDict):
    """
    Sort by attribute
    """

    attribute: typing_extensions.Required[str]
    """
    A slug or ID to identify the attribute to sort by.
    """

    direction: typing_extensions.Required[typing_extensions.Literal["asc", "desc"]]
    """
    The direction to sort the results by.
    """

    field: typing_extensions.NotRequired[str]
    """
    Which field on the value to sort by e.g. "last_name" on a name value.
    """


class _SerializerV2ObjectsRecordsQueryCreateBodySortsItemObj0(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsQueryCreateBodySortsItemObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    attribute: str = pydantic.Field(
        alias="attribute",
    )
    direction: typing_extensions.Literal["asc", "desc"] = pydantic.Field(
        alias="direction",
    )
    field: typing.Optional[str] = pydantic.Field(alias="field", default=None)
