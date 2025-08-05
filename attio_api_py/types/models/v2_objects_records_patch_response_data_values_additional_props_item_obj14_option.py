import pydantic

from .v2_objects_records_patch_response_data_values_additional_props_item_obj14_option_id import (
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj14OptionId,
)


class V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj14Option(
    pydantic.BaseModel
):
    """
    V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj14Option
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: V2ObjectsRecordsPatchResponseDataValuesAdditionalPropsItemObj14OptionId = (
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
