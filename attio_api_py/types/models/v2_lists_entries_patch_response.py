import pydantic

from .v2_lists_entries_patch_response_data import V2ListsEntriesPatchResponseData


class V2ListsEntriesPatchResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2ListsEntriesPatchResponseData = pydantic.Field(
        alias="data",
    )
