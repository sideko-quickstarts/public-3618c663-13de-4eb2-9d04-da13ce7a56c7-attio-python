import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj4(
    typing_extensions.TypedDict, total=False
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj4
    """

    value: typing_extensions.Required[str]
    """
    A date represents a single calendar year, month and day, independent of timezone. If hours, months, seconds or timezones are provided, they will be trimmed. For example, "2023" and "2023-01" will be coerced into "2023-01-01", and "2023-01-02", "2023-01-02T13:00", "2023-01-02T14:00:00", "2023-01-02T15:00:00.000000000", and "2023-01-02T15:00:00.000000000+02:00" will all be coerced to "2023-01-02". If a timezone is provided that would result in a different calendar date in UTC, the date will be coerced to UTC and then the timezone component will be trimmed. For example, the value "2023-01-02T23:00:00-10:00" will be returned as "2023-01-03". The maximum date is "9999-12-31".
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj4(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj4 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    value: str = pydantic.Field(
        alias="value",
    )
