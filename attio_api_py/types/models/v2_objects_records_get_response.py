import pydantic

from .v2_objects_records_get_response_data import V2ObjectsRecordsGetResponseData


class V2ObjectsRecordsGetResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ObjectsRecordsGetResponseData = pydantic.Field(
        alias="data",
    )
