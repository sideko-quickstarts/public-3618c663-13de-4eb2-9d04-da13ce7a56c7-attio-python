import pydantic
import typing

from .attribute import Attribute


class V2AttributesListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[Attribute] = pydantic.Field(
        alias="data",
    )
