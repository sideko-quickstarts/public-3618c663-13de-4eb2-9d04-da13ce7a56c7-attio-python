import pydantic
import typing_extensions


class V2CommentsCreateBodyDataObj1Author(typing_extensions.TypedDict):
    """
    The workspace member who wrote this comment. Note that other types of actors are not currently supported.
    """

    id: typing_extensions.Required[str]

    type_: typing_extensions.Required[typing_extensions.Literal["workspace-member"]]


class _SerializerV2CommentsCreateBodyDataObj1Author(pydantic.BaseModel):
    """
    Serializer for V2CommentsCreateBodyDataObj1Author handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    id: str = pydantic.Field(
        alias="id",
    )
    type_: typing_extensions.Literal["workspace-member"] = pydantic.Field(
        alias="type",
    )
