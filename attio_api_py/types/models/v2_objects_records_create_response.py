import pydantic

from .v2_objects_records_create_response_data import V2ObjectsRecordsCreateResponseData


class V2ObjectsRecordsCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ObjectsRecordsCreateResponseData = pydantic.Field(
        alias="data",
    )
