import pydantic
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj9(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj9
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attribute_type: typing_extensions.Literal["number"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    value: float = pydantic.Field(
        alias="value",
    )
    """
    Numbers are persisted as 64 bit floats.
    """
