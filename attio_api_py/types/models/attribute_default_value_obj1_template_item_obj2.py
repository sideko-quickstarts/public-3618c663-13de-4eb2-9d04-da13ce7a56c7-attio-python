import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj2(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj2
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    attribute_type: typing_extensions.Literal["currency"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    currency_code: typing.Optional[
        typing_extensions.Literal[
            "AED",
            "ARS",
            "AUD",
            "BEL",
            "BRL",
            "CAD",
            "CHF",
            "CLP",
            "CNY",
            "COP",
            "CZK",
            "DKK",
            "EUR",
            "GBP",
            "HKD",
            "ILS",
            "INR",
            "ISK",
            "JPY",
            "KRW",
            "MXN",
            "MYR",
            "NGN",
            "NOK",
            "NTD",
            "NZD",
            "PEN",
            "PHP",
            "PLN",
            "RWF",
            "SAR",
            "SEK",
            "SGD",
            "USD",
            "UYU",
            "XPF",
            "ZAR",
        ]
    ] = pydantic.Field(alias="currency_code", default=None)
    """
    The ISO4217 currency code representing the currency that the value is stored in.
    """
    currency_value: float = pydantic.Field(
        alias="currency_value",
    )
    """
    A numerical representation of the currency value. A decimal with a max of 4 decimal places.
    """
