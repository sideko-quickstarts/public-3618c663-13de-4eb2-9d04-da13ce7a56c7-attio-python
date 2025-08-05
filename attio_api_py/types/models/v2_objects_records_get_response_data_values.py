import pydantic
import typing

from .v2_objects_records_get_response_data_values_additional_props_item_obj0 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj0,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj1 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj1,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj10 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj10,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj11 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj11,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj12 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj12,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj13 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj13,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj14 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj14,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj15 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj15,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj16 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj16,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj2 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj2,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj3 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj3,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj4 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj4,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj5 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj5,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj6 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj6,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj7 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj7,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj8 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj8,
)
from .v2_objects_records_get_response_data_values_additional_props_item_obj9 import (
    V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj9,
)


class V2ObjectsRecordsGetResponseDataValues(pydantic.BaseModel):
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
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj0,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj1,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj2,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj3,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj4,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj5,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj6,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj7,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj8,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj9,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj10,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj11,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj12,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj13,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj14,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj15,
                V2ObjectsRecordsGetResponseDataValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
