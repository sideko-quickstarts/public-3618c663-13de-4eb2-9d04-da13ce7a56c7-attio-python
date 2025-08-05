import pydantic
import typing
import typing_extensions


class V2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj1(
    typing_extensions.TypedDict
):
    """
    V2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj1
    """

    email_address: typing_extensions.NotRequired[str]
    """
    An email address string
    """


class _SerializerV2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj1(
    pydantic.BaseModel
):
    """
    Serializer for V2TasksCreateBodyDataLinkedRecordsItemObj1SlugOrIdOfMatchingAttributeItemObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email_address: typing.Optional[str] = pydantic.Field(
        alias="email_address", default=None
    )
