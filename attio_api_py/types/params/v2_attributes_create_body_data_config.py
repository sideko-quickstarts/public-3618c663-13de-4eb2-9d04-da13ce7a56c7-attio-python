import pydantic
import typing
import typing_extensions

from .v2_attributes_create_body_data_config_currency import (
    V2AttributesCreateBodyDataConfigCurrency,
    _SerializerV2AttributesCreateBodyDataConfigCurrency,
)
from .v2_attributes_create_body_data_config_record_reference import (
    V2AttributesCreateBodyDataConfigRecordReference,
    _SerializerV2AttributesCreateBodyDataConfigRecordReference,
)


class V2AttributesCreateBodyDataConfig(typing_extensions.TypedDict):
    """
    V2AttributesCreateBodyDataConfig
    """

    currency: typing_extensions.NotRequired[V2AttributesCreateBodyDataConfigCurrency]
    """
    Configuration available for attributes of type "currency".
    """

    record_reference: typing_extensions.NotRequired[
        V2AttributesCreateBodyDataConfigRecordReference
    ]
    """
    Configuration available for attributes of type "record-reference".
    """


class _SerializerV2AttributesCreateBodyDataConfig(pydantic.BaseModel):
    """
    Serializer for V2AttributesCreateBodyDataConfig handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    currency: typing.Optional[_SerializerV2AttributesCreateBodyDataConfigCurrency] = (
        pydantic.Field(alias="currency", default=None)
    )
    record_reference: typing.Optional[
        _SerializerV2AttributesCreateBodyDataConfigRecordReference
    ] = pydantic.Field(alias="record_reference", default=None)
