import pydantic
import typing
import typing_extensions

from .status import Status


class AttributeDefaultValueObj1TemplateItemObj13(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj13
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
    status: Status = pydantic.Field(
        alias="status",
    )
