import pydantic
import typing

from .v2_objects_records_patch_response_data_values_additional_props_item_obj0 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj0,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj1 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj1,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj10 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj10,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj11 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj11,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj12 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj12,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj13 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj13,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj14 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj14,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj15 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj15,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj16 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj16,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj2 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj2,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj3 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj3,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj4 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj4,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj5 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj5,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj6 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj6,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj7 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj7,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj8 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj8,
)
from .v2_objects_records_patch_response_data_values_additional_props_item_obj9 import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj9,
)


class V2ObjectsRecordsPatchResponseDataValues(pydantic.BaseModel):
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
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj0,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj1,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj2,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj3,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj4,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj5,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj6,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj7,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj8,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj9,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj10,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj11,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj12,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj13,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj14,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj15,
                V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
