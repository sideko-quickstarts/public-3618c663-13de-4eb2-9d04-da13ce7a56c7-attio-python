import pydantic


class CommentId(pydantic.BaseModel):
    """
    CommentId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    comment_id: str = pydantic.Field(
        alias="comment_id",
    )
    """
    The ID of the comment.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the comment belongs to.
    """
