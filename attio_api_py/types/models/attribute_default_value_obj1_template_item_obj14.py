import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj14(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj14
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["rating"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    value: float = pydantic.Field(
        alias="value",
    )
    """
    A number between 0 and 5 (inclusive) to represent a star rating.
    """
