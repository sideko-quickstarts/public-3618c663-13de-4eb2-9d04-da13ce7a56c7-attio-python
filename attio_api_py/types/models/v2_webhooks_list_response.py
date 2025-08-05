import pydantic
import typing

from .v2_webhooks_list_response_data_item import V2WebhooksListResponseDataItem


class V2WebhooksListResponse(pydantic.BaseModel):
    """
    Success
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    data: typing.List[V2WebhooksListResponseDataItem] = pydantic.Field(
        alias="data",
    )
