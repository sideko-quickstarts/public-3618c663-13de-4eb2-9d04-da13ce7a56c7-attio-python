import pydantic
import typing

from .v2_lists_entries_attributes_values_list_response_data_item_obj0 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj0,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj1 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj1,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj10 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj10,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj11 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj11,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj12 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj12,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj13 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj13,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj14 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj14,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj15 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj15,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj16 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj16,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj2 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj2,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj3 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj3,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj4 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj4,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj5 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj5,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj6 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj6,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj7 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj7,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj8 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj8,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj9 import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj9,
)


class V2ListsEntriesAttributesValuesListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[
        typing.Union[
            V2ListsEntriesAttributesValuesListResponseDataItemObj0,
            V2ListsEntriesAttributesValuesListResponseDataItemObj1,
            V2ListsEntriesAttributesValuesListResponseDataItemObj2,
            V2ListsEntriesAttributesValuesListResponseDataItemObj3,
            V2ListsEntriesAttributesValuesListResponseDataItemObj4,
            V2ListsEntriesAttributesValuesListResponseDataItemObj5,
            V2ListsEntriesAttributesValuesListResponseDataItemObj6,
            V2ListsEntriesAttributesValuesListResponseDataItemObj7,
            V2ListsEntriesAttributesValuesListResponseDataItemObj8,
            V2ListsEntriesAttributesValuesListResponseDataItemObj9,
            V2ListsEntriesAttributesValuesListResponseDataItemObj10,
            V2ListsEntriesAttributesValuesListResponseDataItemObj11,
            V2ListsEntriesAttributesValuesListResponseDataItemObj12,
            V2ListsEntriesAttributesValuesListResponseDataItemObj13,
            V2ListsEntriesAttributesValuesListResponseDataItemObj14,
            V2ListsEntriesAttributesValuesListResponseDataItemObj15,
            V2ListsEntriesAttributesValuesListResponseDataItemObj16,
        ]
    ] = pydantic.Field(
        alias="data",
    )
