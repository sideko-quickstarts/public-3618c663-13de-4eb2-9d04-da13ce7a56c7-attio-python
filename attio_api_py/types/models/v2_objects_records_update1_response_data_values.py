import pydantic
import typing

from .v2_objects_records_update1_response_data_values_additional_props_item_obj0 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj0,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj1 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj1,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj10 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj10,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj11 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj11,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj12 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj12,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj13 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj13,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj14 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj14,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj15 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj15,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj16 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj16,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj2 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj2,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj3 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj3,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj4 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj4,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj5 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj5,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj6 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj6,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj7 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj7,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj8 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj8,
)
from .v2_objects_records_update1_response_data_values_additional_props_item_obj9 import (
    V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj9,
)


class V2ObjectsRecordsUpdate1ResponseDataValues(pydantic.BaseModel):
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
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj0,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj1,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj2,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj3,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj4,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj5,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj6,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj7,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj8,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj9,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj10,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj11,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj12,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj13,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj14,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj15,
                V2ObjectsRecordsUpdate1ResponseDataValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
