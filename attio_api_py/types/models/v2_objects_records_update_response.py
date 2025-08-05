import pydantic

from .v2_objects_records_update_response_data import V2ObjectsRecordsUpdateResponseData


class V2ObjectsRecordsUpdateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ObjectsRecordsUpdateResponseData = pydantic.Field(
        alias="data",
    )
