import pydantic

from .v2_attributes_options_list_response_data_item_id import (
    V2AttributesOptionsListResponseDataItemId,
)


class V2AttributesOptionsListResponseDataItem(pydantic.BaseModel):
    """
    V2AttributesOptionsListResponseDataItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: V2AttributesOptionsListResponseDataItemId = pydantic.Field(
        alias="id",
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
