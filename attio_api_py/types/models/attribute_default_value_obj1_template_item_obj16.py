import pydantic
import typing
import typing_extensions

from .attribute_default_value_obj1_template_item_obj16_option import (
    AttributeDefaultValueObj1TemplateItemObj16Option,
)


class AttributeDefaultValueObj1TemplateItemObj16(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj16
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
    option: AttributeDefaultValueObj1TemplateItemObj16Option = pydantic.Field(
        alias="option",
    )
