import pydantic
import typing


class AttributeConfigRecordReference(pydantic.BaseModel):
    """
    Configuration available for attributes of type "record-reference".
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    allowed_object_ids: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="allowed_object_ids",
    )
    """
    A list of UUIDs to indicate which objects records are allowed to belong to. Leave empty to to allow records from all object types.
    """
