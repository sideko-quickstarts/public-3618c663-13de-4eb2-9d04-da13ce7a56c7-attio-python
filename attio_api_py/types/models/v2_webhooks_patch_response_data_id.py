import pydantic


class V2WebhooksPatchResponseDataId(pydantic.BaseModel):
    """
    V2WebhooksPatchResponseDataId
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
