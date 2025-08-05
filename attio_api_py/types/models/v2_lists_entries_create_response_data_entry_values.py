import pydantic
import typing

from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj0 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj0,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj1 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj1,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj10 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj10,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj11 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj11,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj12 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj12,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj13 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj13,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj14 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj14,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj15 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj15,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj16 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj16,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj2 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj2,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj3 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj3,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj4 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj4,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj5 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj5,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj6 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj6,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj7 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj7,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj8 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj8,
)
from .v2_lists_entries_create_response_data_entry_values_additional_props_item_obj9 import (
    V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj9,
)


class V2ListsEntriesCreateResponseDataEntryValues(pydantic.BaseModel):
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
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj0,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj1,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj2,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj3,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj4,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj5,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj6,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj7,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj8,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj9,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj10,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj11,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj12,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj13,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj14,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj15,
                V2ListsEntriesCreateResponseDataEntryValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
