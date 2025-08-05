import pydantic
import typing

from .thread import Thread


class V2ThreadsListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Thread] = pydantic.Field(
        alias="data",
    )
