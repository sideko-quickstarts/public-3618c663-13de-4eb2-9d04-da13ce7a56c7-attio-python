import pydantic

from .task import Task


class V2TasksCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Task = pydantic.Field(
        alias="data",
    )
