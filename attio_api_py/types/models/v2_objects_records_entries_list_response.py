import pydantic
import typing

from .v2_objects_records_entries_list_response_data_item import (
    V2ObjectsRecordsEntriesListResponseDataItem,
)


class V2ObjectsRecordsEntriesListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[V2ObjectsRecordsEntriesListResponseDataItem] = pydantic.Field(
        alias="data",
    )
