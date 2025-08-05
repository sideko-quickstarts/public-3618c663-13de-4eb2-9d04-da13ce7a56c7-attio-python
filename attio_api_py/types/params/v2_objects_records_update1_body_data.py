import pydantic
import typing
import typing_extensions


class V2ObjectsRecordsUpdate1BodyData(typing_extensions.TypedDict, total=False):
    """
    V2ObjectsRecordsUpdate1BodyData
    """

    values: typing_extensions.Required[typing.Dict[str, typing.Any]]
    """
    An object with an attribute `api_slug` or `attribute_id` as the key, and a single value (for single-select attributes), or an array of values (for single or multi-select attributes) as the values. For complete documentation on values for all attribute types, please see our [attribute type docs](/docs/attribute-types).
    """


class _SerializerV2ObjectsRecordsUpdate1BodyData(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsUpdate1BodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
        extra="allow",
    )
    __pydantic_extra__: typing.Dict[str, typing.Any]

    values: typing.Dict[str, typing.Any] = pydantic.Field(
        alias="values",
    )
