import pydantic
import typing

from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj0 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj0,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj1 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj1,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj10 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj10,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj11 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj11,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj12 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj12,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj13 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj13,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj14 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj14,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj15 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj15,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj16 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj16,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj2 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj2,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj3 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj3,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj4 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj4,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj5 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj5,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj6 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj6,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj7 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj7,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj8 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj8,
)
from .v2_lists_entries_get_response_data_entry_values_additional_props_item_obj9 import (
    V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj9,
)


class V2ListsEntriesGetResponseDataEntryValues(pydantic.BaseModel):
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
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj0,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj1,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj2,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj3,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj4,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj5,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj6,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj7,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj8,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj9,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj10,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj11,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj12,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj13,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj14,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj15,
                V2ListsEntriesGetResponseDataEntryValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
