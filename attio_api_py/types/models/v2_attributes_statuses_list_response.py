import pydantic
import typing

from .status import Status


class V2AttributesStatusesListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Status] = pydantic.Field(
        alias="data",
    )
