import pydantic
import typing

from .meeting import Meeting
from .v2_meetings_list_response_pagination import V2MeetingsListResponsePagination


class V2MeetingsListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Meeting] = pydantic.Field(
        alias="data",
    )
    pagination: V2MeetingsListResponsePagination = pydantic.Field(
        alias="pagination",
    )
