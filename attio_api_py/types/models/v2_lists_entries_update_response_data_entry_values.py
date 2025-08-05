import pydantic
import typing

from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj0 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj0,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj1 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj1,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj10 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj10,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj11 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj11,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj12 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj12,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj13 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj13,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj14 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj14,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj15 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj15,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj16 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj16,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj2 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj2,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj3 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj3,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj4 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj4,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj5 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj5,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj6 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj6,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj7 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj7,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj8 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj8,
)
from .v2_lists_entries_update_response_data_entry_values_additional_props_item_obj9 import (
    V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj9,
)


class V2ListsEntriesUpdateResponseDataEntryValues(pydantic.BaseModel):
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
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj0,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj1,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj2,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj3,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj4,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj5,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj6,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj7,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj8,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj9,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj10,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj11,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj12,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj13,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj14,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj15,
                V2ListsEntriesUpdateResponseDataEntryValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
