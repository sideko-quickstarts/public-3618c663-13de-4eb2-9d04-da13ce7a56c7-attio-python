import pydantic

from .v2_lists_entries_get_response_data import V2ListsEntriesGetResponseData


class V2ListsEntriesGetResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ListsEntriesGetResponseData = pydantic.Field(
        alias="data",
    )
