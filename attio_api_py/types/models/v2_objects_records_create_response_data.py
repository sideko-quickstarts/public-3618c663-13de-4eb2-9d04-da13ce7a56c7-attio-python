import pydantic

from .v2_objects_records_create_response_data_id import (
    V2ObjectsRecordsCreateResponseDataId,
)
from .v2_objects_records_create_response_data_values import (
    V2ObjectsRecordsCreateResponseDataValues,
)


class V2ObjectsRecordsCreateResponseData(pydantic.BaseModel):
    """
    V2ObjectsRecordsCreateResponseData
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
    id: V2ObjectsRecordsCreateResponseDataId = pydantic.Field(
        alias="id",
    )
    values: V2ObjectsRecordsCreateResponseDataValues = pydantic.Field(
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
