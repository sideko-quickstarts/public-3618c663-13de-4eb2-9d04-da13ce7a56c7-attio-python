import pydantic


class V2SelfListResponseObj0(pydantic.BaseModel):
    """
    V2SelfListResponseObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    active: bool = pydantic.Field(
        alias="active",
    )
