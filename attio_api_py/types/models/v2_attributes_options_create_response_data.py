import pydantic

from .v2_attributes_options_create_response_data_id import (
    V2AttributesOptionsCreateResponseDataId,
)


class V2AttributesOptionsCreateResponseData(pydantic.BaseModel):
    """
    V2AttributesOptionsCreateResponseData
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: V2AttributesOptionsCreateResponseDataId = pydantic.Field(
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
