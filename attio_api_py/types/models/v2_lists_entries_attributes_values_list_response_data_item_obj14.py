import pydantic
import typing
import typing_extensions

from .v2_lists_entries_attributes_values_list_response_data_item_obj14_created_by_actor import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj14CreatedByActor,
)
from .v2_lists_entries_attributes_values_list_response_data_item_obj14_option import (
    V2ListsEntriesAttributesValuesListResponseDataItemObj14Option,
)


class V2ListsEntriesAttributesValuesListResponseDataItemObj14(pydantic.BaseModel):
    """
    V2ListsEntriesAttributesValuesListResponseDataItemObj14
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
    attribute_type: typing_extensions.Literal["select"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    created_by_actor: V2ListsEntriesAttributesValuesListResponseDataItemObj14CreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this value.
    """
    option: V2ListsEntriesAttributesValuesListResponseDataItemObj14Option = (
        pydantic.Field(
            alias="option",
        )
    )
