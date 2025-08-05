import pydantic

from .v2_lists_entries_update1_response_data_entry_values_additional_props_item_obj14_option_id import (
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj14OptionId,
)


class V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj14Option(
    pydantic.BaseModel
):
    """
    V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj14Option
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: V2ListsEntriesUpdate1ResponseDataEntryValuesAdditionalPropsItemObj14OptionId = (
        pydantic.Field(
            alias="id",
        )
    )
    is_archived: bool = pydantic.Field(
        alias="is_archived",
    )
    """
    Whether or not to archive the select option. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
    """
    title: str = pydantic.Field(
        alias="title",
    )
    """
    The title of the select option
    """
