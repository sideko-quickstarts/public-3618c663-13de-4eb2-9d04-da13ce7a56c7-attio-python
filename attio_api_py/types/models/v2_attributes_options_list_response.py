import pydantic
import typing

from .v2_attributes_options_list_response_data_item import (
    V2AttributesOptionsListResponseDataItem,
)


class V2AttributesOptionsListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[V2AttributesOptionsListResponseDataItem] = pydantic.Field(
        alias="data",
    )
