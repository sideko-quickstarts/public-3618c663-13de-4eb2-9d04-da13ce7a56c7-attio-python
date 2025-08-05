import pydantic

from .status import Status


class V2AttributesStatusesPatchResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Status = pydantic.Field(
        alias="data",
    )
