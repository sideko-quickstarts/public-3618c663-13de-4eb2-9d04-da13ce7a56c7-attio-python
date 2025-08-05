import pydantic
import typing_extensions


class V2WebhooksListResponseDataItemSubscriptionsItemFilterObj0OrItemObj0(
    pydantic.BaseModel
):
    """
    V2WebhooksListResponseDataItemSubscriptionsItemFilterObj0OrItemObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    field: str = pydantic.Field(
        alias="field",
    )
    operator: typing_extensions.Literal["equals"] = pydantic.Field(
        alias="operator",
    )
    value: str = pydantic.Field(
        alias="value",
    )
