import pydantic
import typing
import typing_extensions

from .v2_attributes_create_body_data_config import (
    V2AttributesCreateBodyDataConfig,
    _SerializerV2AttributesCreateBodyDataConfig,
)
from .v2_attributes_create_body_data_default_value_obj0 import (
    V2AttributesCreateBodyDataDefaultValueObj0,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj0,
)
from .v2_attributes_create_body_data_default_value_obj1 import (
    V2AttributesCreateBodyDataDefaultValueObj1,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1,
)


class V2AttributesCreateBodyData(typing_extensions.TypedDict, total=False):
    """
    V2AttributesCreateBodyData
    """

    api_slug: typing_extensions.Required[str]
    """
    A unique, human-readable slug to access the attribute through URLs and API calls. Formatted in snake case.
    """

    config: typing_extensions.Required[V2AttributesCreateBodyDataConfig]

    default_value: typing_extensions.NotRequired[
        typing.Optional[
            typing.Union[
                V2AttributesCreateBodyDataDefaultValueObj0,
                V2AttributesCreateBodyDataDefaultValueObj1,
            ]
        ]
    ]
    """
    The default value for this attribute. Static values are used to directly populate values using their contents. Dynamic values are used to lookup data at the point of creation. For example, you could use a dynamic value to insert a value for the currently logged in user. Which default values are available is dependent on the type of the attribute. Default values are not currently supported on people or company objects.
    """

    description: typing_extensions.Required[typing.Optional[str]]
    """
    A text description for the attribute.
    """

    is_multiselect: typing_extensions.Required[bool]
    """
    Whether or not this attribute can have multiple values. Multiselect is only available on some value types.
    """

    is_required: typing_extensions.Required[bool]
    """
    When `is_required` is `true`, new records/entries must have a value for this attribute. If `false`, values may be `null`. This value does not affect existing data and you do not need to backfill `null` values if changing `is_required` from `false` to `true`.
    """

    is_unique: typing_extensions.Required[bool]
    """
    Whether or not new values for this attribute must be unique. Uniqueness restrictions are only applied to new data and do not apply retroactively to previously created data.
    """

    title: typing_extensions.Required[str]
    """
    The name of the attribute. The title will be visible across Attio's UI.
    """

    type_: typing_extensions.Required[
        typing_extensions.Literal[
            "actor-reference",
            "checkbox",
            "currency",
            "date",
            "domain",
            "email-address",
            "location",
            "number",
            "phone-number",
            "rating",
            "record-reference",
            "select",
            "status",
            "text",
            "timestamp",
        ]
    ]
    """
    The type of the attribute. This value affects the possible `config` values. Attributes of type "status" are not supported on objects.
    """


class _SerializerV2AttributesCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2AttributesCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    api_slug: str = pydantic.Field(
        alias="api_slug",
    )
    config: _SerializerV2AttributesCreateBodyDataConfig = pydantic.Field(
        alias="config",
    )
    default_value: typing.Optional[
        typing.Union[
            _SerializerV2AttributesCreateBodyDataDefaultValueObj0,
            _SerializerV2AttributesCreateBodyDataDefaultValueObj1,
        ]
    ] = pydantic.Field(alias="default_value", default=None)
    description: typing.Optional[str] = pydantic.Field(
        alias="description",
    )
    is_multiselect: bool = pydantic.Field(
        alias="is_multiselect",
    )
    is_required: bool = pydantic.Field(
        alias="is_required",
    )
    is_unique: bool = pydantic.Field(
        alias="is_unique",
    )
    title: str = pydantic.Field(
        alias="title",
    )
    type_: typing_extensions.Literal[
        "actor-reference",
        "checkbox",
        "currency",
        "date",
        "domain",
        "email-address",
        "location",
        "number",
        "phone-number",
        "rating",
        "record-reference",
        "select",
        "status",
        "text",
        "timestamp",
    ] = pydantic.Field(
        alias="type",
    )
