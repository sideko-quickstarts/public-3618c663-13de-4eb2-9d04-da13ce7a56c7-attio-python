import pydantic

from .v2_objects_records_patch_response_data import V2ObjectsRecordsPatchResponseData


class V2ObjectsRecordsPatchResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ObjectsRecordsPatchResponseData = pydantic.Field(
        alias="data",
    )
