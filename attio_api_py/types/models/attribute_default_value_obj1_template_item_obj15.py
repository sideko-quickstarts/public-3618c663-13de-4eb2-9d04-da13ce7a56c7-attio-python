import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj15(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj15
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["select"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    option: str = pydantic.Field(
        alias="option",
    )
    """
    The UUID identifying the selected select option.
    """
