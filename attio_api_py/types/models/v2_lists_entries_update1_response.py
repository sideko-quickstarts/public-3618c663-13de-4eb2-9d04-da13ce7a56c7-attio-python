import pydantic

from .v2_lists_entries_update1_response_data import V2ListsEntriesUpdate1ResponseData


class V2ListsEntriesUpdate1Response(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ListsEntriesUpdate1ResponseData = pydantic.Field(
        alias="data",
    )
