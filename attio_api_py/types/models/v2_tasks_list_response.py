import pydantic
import typing

from .task import Task


class V2TasksListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Task] = pydantic.Field(
        alias="data",
    )
