import pydantic
import typing

from .object import Object


class V2ObjectsListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Object] = pydantic.Field(
        alias="data",
    )
