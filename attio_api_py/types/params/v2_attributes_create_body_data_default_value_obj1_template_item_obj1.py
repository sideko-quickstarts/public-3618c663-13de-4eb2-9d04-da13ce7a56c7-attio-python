import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj1(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj1
    """

    workspace_member_email_address: typing_extensions.Required[str]
    """
    Workspace member actors can be referenced by email address as well as actor ID.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj1(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    workspace_member_email_address: str = pydantic.Field(
        alias="workspace_member_email_address",
    )
