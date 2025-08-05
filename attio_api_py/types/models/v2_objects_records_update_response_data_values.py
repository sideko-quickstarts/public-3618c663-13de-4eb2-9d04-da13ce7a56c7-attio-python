import pydantic
import typing

from .v2_objects_records_update_response_data_values_additional_props_item_obj0 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj0,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj1 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj1,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj10 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj10,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj11 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj11,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj12 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj12,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj13 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj13,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj14 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj14,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj15 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj15,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj16 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj16,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj2 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj2,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj3 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj3,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj4 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj4,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj5 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj5,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj6 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj6,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj7 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj7,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj8 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj8,
)
from .v2_objects_records_update_response_data_values_additional_props_item_obj9 import (
    V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj9,
)


class V2ObjectsRecordsUpdateResponseDataValues(pydantic.BaseModel):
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
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj0,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj1,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj2,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj3,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj4,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj5,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj6,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj7,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj8,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj9,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj10,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj11,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj12,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj13,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj14,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj15,
                V2ObjectsRecordsUpdateResponseDataValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
