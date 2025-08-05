import pydantic

from .list import List


class V2ListsCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: List = pydantic.Field(
        alias="data",
    )
