import pydantic

from .attribute_config_currency import AttributeConfigCurrency
from .attribute_config_record_reference import AttributeConfigRecordReference


class AttributeConfig(pydantic.BaseModel):
    """
    Additional, type-dependent configuration for the attribute.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    currency: AttributeConfigCurrency = pydantic.Field(
        alias="currency",
    )
    """
    Configuration available for attributes of type "currency".
    """
    record_reference: AttributeConfigRecordReference = pydantic.Field(
        alias="record_reference",
    )
    """
    Configuration available for attributes of type "record-reference".
    """
