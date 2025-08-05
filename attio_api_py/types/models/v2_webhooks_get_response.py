import pydantic

from .v2_webhooks_get_response_data import V2WebhooksGetResponseData


class V2WebhooksGetResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2WebhooksGetResponseData = pydantic.Field(
        alias="data",
    )
