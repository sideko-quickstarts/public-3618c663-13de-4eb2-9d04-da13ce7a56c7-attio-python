import pydantic

from .attribute import Attribute


class V2AttributesCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Attribute = pydantic.Field(
        alias="data",
    )
