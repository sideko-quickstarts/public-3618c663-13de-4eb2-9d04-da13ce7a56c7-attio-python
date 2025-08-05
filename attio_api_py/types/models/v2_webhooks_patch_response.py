import pydantic

from .v2_webhooks_patch_response_data import V2WebhooksPatchResponseData


class V2WebhooksPatchResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2WebhooksPatchResponseData = pydantic.Field(
        alias="data",
    )
