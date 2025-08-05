import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj6(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj6
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["record-reference"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    target_object: str = pydantic.Field(
        alias="target_object",
    )
    """
    A slug identifying the object that the referenced record belongs to.
    """
    target_record_id: str = pydantic.Field(
        alias="target_record_id",
    )
    """
    A UUID to identify the referenced record.
    """
