import pydantic

from .v2_objects_records_patch_response_data_id import (
    V2ObjectsRecordsPatchResponseDataId,
)
from .v2_objects_records_patch_response_data_values import (
    V2ObjectsRecordsPatchResponseDataValues,
)


class V2ObjectsRecordsPatchResponseData(pydantic.BaseModel):
    """
    V2ObjectsRecordsPatchResponseData
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When this record was created.
    """
    id: V2ObjectsRecordsPatchResponseDataId = pydantic.Field(
        alias="id",
    )
    values: V2ObjectsRecordsPatchResponseDataValues = pydantic.Field(
        alias="values",
    )
    """
    A record type with an attribute `api_slug` as the key, and an array of value objects as the values.
    """
    web_url: str = pydantic.Field(
        alias="web_url",
    )
    """
    A URL that links directly to the record page in the Attio web application.
    """
