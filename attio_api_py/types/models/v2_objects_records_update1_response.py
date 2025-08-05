import pydantic

from .v2_objects_records_update1_response_data import (
    V2ObjectsRecordsUpdate1ResponseData,
)


class V2ObjectsRecordsUpdate1Response(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ObjectsRecordsUpdate1ResponseData = pydantic.Field(
        alias="data",
    )
