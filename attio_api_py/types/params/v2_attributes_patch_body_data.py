import pydantic
import typing
import typing_extensions

from .v2_attributes_patch_body_data_config import (
    V2AttributesPatchBodyDataConfig,
    _SerializerV2AttributesPatchBodyDataConfig,
)
from .v2_attributes_patch_body_data_default_value_obj0 import (
    V2AttributesPatchBodyDataDefaultValueObj0,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj0,
)
from .v2_attributes_patch_body_data_default_value_obj1 import (
    V2AttributesPatchBodyDataDefaultValueObj1,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1,
)


class V2AttributesPatchBodyData(typing_extensions.TypedDict, total=False):
    """
    V2AttributesPatchBodyData
    """

    api_slug: typing_extensions.NotRequired[str]
    """
    A unique, human-readable slug to access the attribute through URLs and API calls. Formatted in snake case.
    """

    config: typing_extensions.NotRequired[V2AttributesPatchBodyDataConfig]
    """
    Additional, type-dependent configuration for the attribute.
    """

    default_value: typing_extensions.NotRequired[
        typing.Optional[
            typing.Union[
                V2AttributesPatchBodyDataDefaultValueObj0,
                V2AttributesPatchBodyDataDefaultValueObj1,
            ]
        ]
    ]
    """
    The default value for this attribute. Static values are used to directly populate values using their contents. Dynamic values are used to lookup data at the point of creation. For example, you could use a dynamic value to insert a value for the currently logged in user. Which default values are available is dependent on the type of the attribute. Default values are not currently supported on people or company objects.
    """

    description: typing_extensions.NotRequired[typing.Optional[str]]
    """
    A text description for the attribute.
    """

    is_archived: typing_extensions.NotRequired[bool]
    """
    Whether the attribute has been archived or not. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
    """

    is_required: typing_extensions.NotRequired[bool]
    """
    When `is_required` is `true`, new records/entries must have a value for this attribute. If `false`, values may be `null`. This value does not affect existing data and you do not need to backfill `null` values if changing `is_required` from `false` to `true`.
    """

    is_unique: typing_extensions.NotRequired[bool]
    """
    Whether or not new values for this attribute must be unique. Uniqueness restrictions are only applied to new data and do not apply retroactively to previously created data.
    """

    title: typing_extensions.NotRequired[str]
    """
    The name of the attribute. The title will be visible across Attio's UI.
    """


class _SerializerV2AttributesPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2AttributesPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    api_slug: typing.Optional[str] = pydantic.Field(alias="api_slug", default=None)
    config: typing.Optional[_SerializerV2AttributesPatchBodyDataConfig] = (
        pydantic.Field(alias="config", default=None)
    )
    default_value: typing.Optional[
        typing.Union[
            _SerializerV2AttributesPatchBodyDataDefaultValueObj0,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1,
        ]
    ] = pydantic.Field(alias="default_value", default=None)
    description: typing.Optional[str] = pydantic.Field(
        alias="description", default=None
    )
    is_archived: typing.Optional[bool] = pydantic.Field(
        alias="is_archived", default=None
    )
    is_required: typing.Optional[bool] = pydantic.Field(
        alias="is_required", default=None
    )
    is_unique: typing.Optional[bool] = pydantic.Field(alias="is_unique", default=None)
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
