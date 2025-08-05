import pydantic
import typing

from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj0 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj0,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj1 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj1,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj10 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj10,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj11 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj11,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj12 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj12,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj13 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj13,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj14 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj14,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj15 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj15,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj16 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj16,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj2 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj2,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj3 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj3,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj4 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj4,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj5 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj5,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj6 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj6,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj7 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj7,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj8 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj8,
)
from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj9 import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj9,
)


class V2ObjectsRecordsQueryCreateResponseDataItemValues(pydantic.BaseModel):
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
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj0,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj1,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj2,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj3,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj4,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj5,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj6,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj7,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj8,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj9,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj10,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj11,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj12,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj13,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj14,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj15,
                V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
