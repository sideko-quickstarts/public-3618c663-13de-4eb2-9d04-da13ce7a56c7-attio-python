import pydantic
import typing

from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj0 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj0,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj1 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj1,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj10 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj10,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj11 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj11,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj12 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj12,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj13 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj13,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj14 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj14,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj15 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj15,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj16 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj16,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj2 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj2,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj3 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj3,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj4 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj4,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj5 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj5,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj6 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj6,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj7 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj7,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj8 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj8,
)
from .v2_lists_entries_query_create_response_data_item_entry_values_additional_props_item_obj9 import (
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj9,
)


class V2ListsEntriesQueryCreateResponseDataItemEntryValues(pydantic.BaseModel):
    """
    A list of attribute values for the list entry (not attribute values for its parent record).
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
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj0,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj1,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj2,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj3,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj4,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj5,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj6,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj7,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj8,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj9,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj10,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj11,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj12,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj13,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj14,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj15,
                V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
