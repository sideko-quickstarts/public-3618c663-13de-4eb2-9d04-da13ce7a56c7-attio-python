import pydantic
import typing
import typing_extensions

from .v2_objects_records_query_create_response_data_item_values_additional_props_item_obj1_created_by_actor import (
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj1CreatedByActor,
)


class V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj1(
    pydantic.BaseModel
):
    """
    V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        extra="allow",
    )

    __pydantic_extra__: typing.Dict[str, typing.Any]

    active_from: str = pydantic.Field(
        alias="active_from",
    )
    """
    The point in time at which this value was made "active". `active_from` can be considered roughly analogous to `created_at`.
    """
    active_until: typing.Optional[str] = pydantic.Field(
        alias="active_until",
    )
    """
    The point in time at which this value was deactivated. If `null`, the value is active.
    """
    attribute_type: typing_extensions.Literal["checkbox"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ObjectsRecordsQueryCreateResponseDataItemValuesAdditionalPropsItemObj1CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    value: bool = pydantic.Field(
        alias="value",
    )
    """
    A boolean representing whether the checkbox is checked or not. The string values 'true' and 'false' are also accepted.
    """
