import pydantic
import typing
import typing_extensions

from .attribute_default_value_obj1_template_item_obj7_owner_actor import (
    AttributeDefaultValueObj1TemplateItemObj7OwnerActor,
)


class AttributeDefaultValueObj1TemplateItemObj7(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj7
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["interaction"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    interacted_at: str = pydantic.Field(
        alias="interacted_at",
    )
    """
    When the interaction occurred.
    """
    interaction_type: typing_extensions.Literal[
        "calendar-event", "call", "chat-thread", "email", "in-person-meeting", "meeting"
    ] = pydantic.Field(
        alias="interaction_type",
    )
    """
    The type of interaction e.g. calendar or email.
    """
    owner_actor: AttributeDefaultValueObj1TemplateItemObj7OwnerActor = pydantic.Field(
        alias="owner_actor",
    )
    """
    The actor that created this value.
    """
