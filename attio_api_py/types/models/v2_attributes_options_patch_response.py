import pydantic

from .v2_attributes_options_patch_response_data import (
    V2AttributesOptionsPatchResponseData,
)


class V2AttributesOptionsPatchResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2AttributesOptionsPatchResponseData = pydantic.Field(
        alias="data",
    )
