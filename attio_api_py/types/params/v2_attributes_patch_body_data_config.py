import pydantic
import typing
import typing_extensions

from .v2_attributes_patch_body_data_config_currency import (
    V2AttributesPatchBodyDataConfigCurrency,
    _SerializerV2AttributesPatchBodyDataConfigCurrency,
)
from .v2_attributes_patch_body_data_config_record_reference import (
    V2AttributesPatchBodyDataConfigRecordReference,
    _SerializerV2AttributesPatchBodyDataConfigRecordReference,
)


class V2AttributesPatchBodyDataConfig(typing_extensions.TypedDict):
    """
    Additional, type-dependent configuration for the attribute.
    """

    currency: typing_extensions.NotRequired[V2AttributesPatchBodyDataConfigCurrency]
    """
    Configuration available for attributes of type "currency".
    """

    record_reference: typing_extensions.NotRequired[
        V2AttributesPatchBodyDataConfigRecordReference
    ]
    """
    Configuration available for attributes of type "record-reference".
    """


class _SerializerV2AttributesPatchBodyDataConfig(pydantic.BaseModel):
    """
    Serializer for V2AttributesPatchBodyDataConfig handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    currency: typing.Optional[_SerializerV2AttributesPatchBodyDataConfigCurrency] = (
        pydantic.Field(alias="currency", default=None)
    )
    record_reference: typing.Optional[
        _SerializerV2AttributesPatchBodyDataConfigRecordReference
    ] = pydantic.Field(alias="record_reference", default=None)
