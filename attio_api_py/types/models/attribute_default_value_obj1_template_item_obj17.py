import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj17(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj17
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["text"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    value: str = pydantic.Field(
        alias="value",
    )
    """
    A raw text field. Values are limited to 10MB.
    """
