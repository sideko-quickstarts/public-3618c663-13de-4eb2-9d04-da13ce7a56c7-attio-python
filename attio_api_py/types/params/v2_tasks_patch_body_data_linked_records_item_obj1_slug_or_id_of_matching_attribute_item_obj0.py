import pydantic
import typing
import typing_extensions


class V2TasksPatchBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj0(
    typing_extensions.TypedDict
):
    """
    V2TasksPatchBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj0
    """

    domain: typing_extensions.NotRequired[str]
    """
    The full domain of the website.
    """


class _SerializerV2TasksPatchBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj0(
    pydantic.BaseModel
):
    """
    Serializer for V2TasksPatchBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj0 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    domain: typing.Optional[str] = pydantic.Field(alias="domain", default=None)
