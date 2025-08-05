import pydantic
import typing

from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj0 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj0,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj1 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj1,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj10 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj10,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj11 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj11,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj12 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj12,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj13 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj13,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj14 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj14,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj15 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj15,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj16 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj16,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj2 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj2,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj3 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj3,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj4 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj4,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj5 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj5,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj6 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj6,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj7 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj7,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj8 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj8,
)
from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj9 import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj9,
)


class V2ListsEntriesUpdate1ResponseDataEntryValues(pydantic.BaseModel):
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
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj0,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj1,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj2,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj3,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj4,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj5,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj6,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj7,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj8,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj9,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj10,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj11,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj12,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj13,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj14,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj15,
                V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
