import pydantic
import typing


class V2MeetingsListResponsePagination(pydantic.BaseModel):
    """
    V2MeetingsListResponsePagination
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    next_cursor: typing.Optional[str] = pydantic.Field(
        alias="next_cursor",
    )
