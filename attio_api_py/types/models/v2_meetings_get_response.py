import pydantic

from .meeting import Meeting


class V2MeetingsGetResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Meeting = pydantic.Field(
        alias="data",
    )
