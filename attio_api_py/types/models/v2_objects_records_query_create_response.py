import pydantic
import typing

from .v2_objects_records_query_create_response_data_item import (
    V2ObjectsRecordsQueryCreateResponseDataItem,
)


class V2ObjectsRecordsQueryCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[V2ObjectsRecordsQueryCreateResponseDataItem] = pydantic.Field(
        alias="data",
    )
