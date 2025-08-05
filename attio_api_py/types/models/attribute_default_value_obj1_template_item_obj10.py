import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj10(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj10
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["personal-name"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    first_name: str = pydantic.Field(
        alias="first_name",
    )
    """
    The first name.
    """
    full_name: str = pydantic.Field(
        alias="full_name",
    )
    """
    The full name.
    """
    last_name: str = pydantic.Field(
        alias="last_name",
    )
    """
    The last name.
    """
