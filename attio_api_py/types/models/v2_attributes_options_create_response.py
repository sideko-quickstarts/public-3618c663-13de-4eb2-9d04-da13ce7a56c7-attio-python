import pydantic

from .v2_attributes_options_create_response_data import (
    V2AttributesOptionsCreateResponseData,
)


class V2AttributesOptionsCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2AttributesOptionsCreateResponseData = pydantic.Field(
        alias="data",
    )
