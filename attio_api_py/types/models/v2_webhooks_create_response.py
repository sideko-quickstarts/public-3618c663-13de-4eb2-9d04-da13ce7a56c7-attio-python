import pydantic

from .v2_webhooks_create_response_data import V2WebhooksCreateResponseData


class V2WebhooksCreateResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: V2WebhooksCreateResponseData = pydantic.Field(
        alias="data",
    )
