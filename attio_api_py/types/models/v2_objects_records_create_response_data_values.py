import pydantic
import typing

from .v2_objects_records_create_response_data_values_additional_props_item_obj0 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj0,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj1 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj1,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj10 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj10,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj11 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj11,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj12 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj12,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj13 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj13,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj14 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj14,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj15 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj15,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj16 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj16,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj2 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj2,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj3 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj3,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj4 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj4,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj5 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj5,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj6 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj6,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj7 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj8 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj8,
)
from .v2_objects_records_create_response_data_values_additional_props_item_obj9 import (
    V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj9,
)


class V2ObjectsRecordsCreateResponseDataValues(pydantic.BaseModel):
    """
    A record type with an attribute `api_slug` as the key, and an array of value objects as the values.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[
        str,
        typing.List[
            typing.Union[
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj0,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj1,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj2,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj3,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj4,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj5,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj6,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj7,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj8,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj9,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj10,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj11,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj12,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj13,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj14,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj15,
                V2ObjectsRecordsCreateResponseDataValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
