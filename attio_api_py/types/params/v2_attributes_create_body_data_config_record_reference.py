import pydantic
import typing
import typing_extensions


class V2AttributesCreateBodyDataConfigRecordReference(typing_extensions.TypedDict):
    """
    Configuration available for attributes of type "record-reference".
    """

    allowed_objects: typing_extensions.Required[typing.List[str]]
    """
    A list of slugs or UUIDs to indicate which objects records are allowed to belong to. Leave empty to to allow records from all object types.
    """


class _SerializerV2AttributesCreateBodyDataConfigRecordReference(pydantic.BaseModel):
    """
    Serializer for V2AttributesCreateBodyDataConfigRecordReference handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    allowed_objects: typing.List[str] = pydantic.Field(
        alias="allowed_objects",
    )
