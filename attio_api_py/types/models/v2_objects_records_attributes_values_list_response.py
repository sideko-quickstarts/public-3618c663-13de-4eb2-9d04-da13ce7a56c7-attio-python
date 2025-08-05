import pydantic
import typing

from .v2_objects_records_attributes_values_list_response_data_item_obj0 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj0,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj1 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj1,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj10 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj10,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj11 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj11,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj12 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj12,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj13 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj13,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj14 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj14,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj15 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj15,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj16 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj16,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj2 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj2,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj3 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj3,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj4 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj4,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj5 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj5,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj6 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj6,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj7 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj7,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj8 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj8,
)
from .v2_objects_records_attributes_values_list_response_data_item_obj9 import (
    V2ObjectsRecordsAttributesValuesListResponseDataItemObj9,
)


class V2ObjectsRecordsAttributesValuesListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[
        typing.Union[
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj0,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj1,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj2,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj3,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj4,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj5,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj6,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj7,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj8,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj9,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj10,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj11,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj12,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj13,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj14,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj15,
            V2ObjectsRecordsAttributesValuesListResponseDataItemObj16,
        ]
    ] = pydantic.Field(
        alias="data",
    )
