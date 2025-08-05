import pydantic
import typing
import typing_extensions


class AttributeConfigCurrency(pydantic.BaseModel):
    """
    Configuration available for attributes of type "currency".
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    default_currency_code: typing.Optional[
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
    ] = pydantic.Field(
        alias="default_currency_code",
    )
    """
    The ISO4217 code representing the currency that values for this attribute should be stored in.
    """
    display_type: typing.Optional[
        typing_extensions.Literal["code", "name", "narrowSymbol", "symbol"]
    ] = pydantic.Field(
        alias="display_type",
    )
    """
    How the currency should be displayed across the app. "code" will display the ISO currency code e.g. "USD", "name" will display the localized currency name e.g. "British pound", "narrowSymbol" will display "$1" instead of "US$1" and "symbol" will display a localized currency symbol such as "$".
    """
