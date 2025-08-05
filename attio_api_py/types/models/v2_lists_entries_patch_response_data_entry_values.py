import pydantic
import typing

from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj0 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj0,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj1 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj1,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj10 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj10,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj11 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj11,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj12 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj12,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj13 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj13,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj14 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj14,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj15 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj15,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj16 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj16,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj2 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj2,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj3 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj3,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj4 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj4,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj5 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj5,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj6 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj6,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj7 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj7,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj8 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj8,
)
from .v2_lists_entries_patch_response_data_entry_values_additional_props_item_obj9 import (
    V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj9,
)


class V2ListsEntriesPatchResponseDataEntryValues(pydantic.BaseModel):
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
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj0,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj1,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj2,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj3,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj4,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj5,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj6,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj7,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj8,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj9,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj10,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj11,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj12,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj13,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj14,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj15,
                V2ListsEntriesPatchResponseDataEntryValuesAdditionalPropsItemObj16,
            ]
        ],
    ]
