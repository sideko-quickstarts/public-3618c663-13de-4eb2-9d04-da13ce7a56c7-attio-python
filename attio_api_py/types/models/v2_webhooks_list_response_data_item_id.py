import pydantic


class V2WebhooksListResponseDataItemId(pydantic.BaseModel):
    """
    V2WebhooksListResponseDataItemId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    webhook_id: str = pydantic.Field(
        alias="webhook_id",
    )
    """
    The ID of the webhook.
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace the webhook belongs to.
    """
