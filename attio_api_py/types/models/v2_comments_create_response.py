import pydantic

from .comment import Comment


class V2CommentsCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: Comment = pydantic.Field(
        alias="data",
    )
