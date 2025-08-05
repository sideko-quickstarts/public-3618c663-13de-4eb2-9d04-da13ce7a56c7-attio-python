import pydantic
import typing

from .list import List


class V2ListsListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[List] = pydantic.Field(
        alias="data",
    )
