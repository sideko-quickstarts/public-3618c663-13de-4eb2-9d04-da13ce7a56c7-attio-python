import pydantic
import typing
import typing_extensions


class V2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj2(
    typing_extensions.TypedDict
):
    """
    V2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj2
    """

    value: typing_extensions.NotRequired[float]
    """
    Numbers are persisted as 64 bit floats.
    """


class _SerializerV2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj2(
    pydantic.BaseModel
):
    """
    Serializer for V2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj2 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    value: typing.Optional[float] = pydantic.Field(alias="value", default=None)
