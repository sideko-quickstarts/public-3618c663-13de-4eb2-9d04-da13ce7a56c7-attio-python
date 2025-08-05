import pydantic

from .v2_lists_entries_update_response_data import V2ListsEntriesUpdateResponseData


class V2ListsEntriesUpdateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ListsEntriesUpdateResponseData = pydantic.Field(
        alias="data",
    )
