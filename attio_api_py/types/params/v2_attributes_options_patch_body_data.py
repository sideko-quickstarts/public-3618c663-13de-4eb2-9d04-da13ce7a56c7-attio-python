import pydantic
import typing
import typing_extensions


class V2AttributesOptionsPatchBodyData(typing_extensions.TypedDict):
    """
    V2AttributesOptionsPatchBodyData
    """

    is_archived: typing_extensions.NotRequired[bool]
    """
    Whether or not to archive the select option. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
    """

    title: typing_extensions.NotRequired[str]
    """
    The Title of the select option
    """


class _SerializerV2AttributesOptionsPatchBodyData(pydantic.BaseModel):
    """
    Serializer for V2AttributesOptionsPatchBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    is_archived: typing.Optional[bool] = pydantic.Field(
        alias="is_archived", default=None
    )
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
