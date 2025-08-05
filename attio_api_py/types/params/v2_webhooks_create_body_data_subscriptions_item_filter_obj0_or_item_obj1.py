import pydantic
import typing_extensions


class V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1(
    typing_extensions.TypedDict
):
    """
    V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1
    """

    field: typing_extensions.Required[str]

    operator: typing_extensions.Required[typing_extensions.Literal["not_equals"]]

    value: typing_extensions.Required[str]


class _SerializerV2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1(
    pydantic.BaseModel
):
    """
    Serializer for V2WebhooksCreateBodyDataSubscriptionsItemFilterObj0OrItemObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    field: str = pydantic.Field(
        alias="field",
    )
    operator: typing_extensions.Literal["not_equals"] = pydantic.Field(
        alias="operator",
    )
    value: str = pydantic.Field(
        alias="value",
    )
