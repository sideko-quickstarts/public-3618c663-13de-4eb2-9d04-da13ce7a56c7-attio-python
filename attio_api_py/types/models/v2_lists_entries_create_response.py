import pydantic

from .v2_lists_entries_create_response_data import V2ListsEntriesCreateResponseData


class V2ListsEntriesCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ListsEntriesCreateResponseData = pydantic.Field(
        alias="data",
    )
