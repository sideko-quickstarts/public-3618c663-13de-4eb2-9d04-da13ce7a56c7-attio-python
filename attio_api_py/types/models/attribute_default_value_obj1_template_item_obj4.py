import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj4(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj4
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["domain"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    domain: str = pydantic.Field(
        alias="domain",
    )
    root_domain: str = pydantic.Field(
        alias="root_domain",
    )
