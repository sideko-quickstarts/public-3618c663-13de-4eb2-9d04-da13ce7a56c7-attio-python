import pydantic
import typing

from .v2_lists_entries_query_create_response_data_item import (
    V2ListsEntriesQueryCreateResponseDataItem,
)


class V2ListsEntriesQueryCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[V2ListsEntriesQueryCreateResponseDataItem] = pydantic.Field(
        alias="data",
    )
