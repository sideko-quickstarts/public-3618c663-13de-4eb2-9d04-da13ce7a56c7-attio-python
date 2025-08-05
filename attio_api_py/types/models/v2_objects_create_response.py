import pydantic

from .object import Object


class V2ObjectsCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Object = pydantic.Field(
        alias="data",
    )
