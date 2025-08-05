import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj1(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["checkbox"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    value: bool = pydantic.Field(
        alias="value",
    )
    """
    A boolean representing whether the checkbox is checked or not. The string values 'true' and 'false' are also accepted.
    """
