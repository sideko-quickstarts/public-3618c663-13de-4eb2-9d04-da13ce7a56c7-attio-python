import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj12(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj12
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["status"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    status: str = pydantic.Field(
        alias="status",
    )
    """
    The UUID identifying the selected status.
    """
