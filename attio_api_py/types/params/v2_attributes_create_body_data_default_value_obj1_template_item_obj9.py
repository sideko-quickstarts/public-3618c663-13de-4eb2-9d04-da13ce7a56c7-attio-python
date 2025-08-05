import pydantic
import typing
import typing_extensions

from .v2_attributes_create_body_data_default_value_obj1_template_item_obj9_owner_actor import (
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor,
)


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9
    """

    interacted_at: typing_extensions.Required[str]
    """
    When the interaction occurred.
    """

    interaction_type: typing_extensions.Required[
        typing_extensions.Literal[
            "calendar-event",
            "call",
            "chat-thread",
            "email",
            "in-person-meeting",
            "meeting",
        ]
    ]
    """
    The type of interaction e.g. calendar or email.
    """

    owner_actor: typing_extensions.Required[
        V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor
    ]
    """
    The actor that created this value.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    interacted_at: str = pydantic.Field(
        alias="interacted_at",
    )
    interaction_type: typing_extensions.Literal[
        "calendar-event", "call", "chat-thread", "email", "in-person-meeting", "meeting"
    ] = pydantic.Field(
        alias="interaction_type",
    )
    owner_actor: _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj9OwnerActor = pydantic.Field(
        alias="owner_actor",
    )
