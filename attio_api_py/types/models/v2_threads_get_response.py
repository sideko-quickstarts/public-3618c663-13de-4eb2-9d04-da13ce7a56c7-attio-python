import pydantic

from .thread import Thread


class V2ThreadsGetResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Thread = pydantic.Field(
        alias="data",
    )
