import pydantic
import typing
import typing_extensions

from .attribute_config import AttributeConfig
from .attribute_default_value_obj0 import AttributeDefaultValueObj0
from .attribute_default_value_obj1 import AttributeDefaultValueObj1
from .attribute_id import AttributeId
from .attribute_relationship import AttributeRelationship


class Attribute(pydantic.BaseModel):
    """
    Attribute
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_slug: str = pydantic.Field(
        alias="api_slug",
    )
    """
    A unique slug for the attribute for use in API responses and URLs. Formatted in snake case.
    """
    config: AttributeConfig = pydantic.Field(
        alias="config",
    )
    """
    Additional, type-dependent configuration for the attribute.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When this attribute was created.
    """
    default_value: typing.Optional[
        typing.Union[AttributeDefaultValueObj0, AttributeDefaultValueObj1]
    ] = pydantic.Field(
        alias="default_value",
    )
    """
    The default value for this attribute. Static values are used to directly populate values using their contents. Dynamic values are used to lookup data at the point of creation. For example, you could use a dynamic value to insert a value for the currently logged in user. Which default values are available is dependent on the type of the attribute.
    """
    description: typing.Optional[str] = pydantic.Field(
        alias="description",
    )
    """
    A text description of the attribute.
    """
    id: AttributeId = pydantic.Field(
        alias="id",
    )
    is_archived: bool = pydantic.Field(
        alias="is_archived",
    )
    """
    Whether this attribute has been archived. Archived attributes are hidden from most UI, but can be restored either over the API or in workspace settings. See the [guide on archiving and deleting](/docs/archiving-vs-deleting)for more information.
    """
    is_default_value_enabled: bool = pydantic.Field(
        alias="is_default_value_enabled",
    )
    """
    Whether this attribute has a default value enabled. Must be `true` when `is_required` is `true`.
    """
    is_multiselect: bool = pydantic.Field(
        alias="is_multiselect",
    )
    """
    Whether or not this attribute can have multiple values. Multiselect is only available on some value types.
    """
    is_required: bool = pydantic.Field(
        alias="is_required",
    )
    """
    When `is_required` is `true`, new records/entries must have a value for this attribute. If `false`, values may be `null`. This value does not affect existing data and you do not need to backfill `null` values if changing `is_required` from `false` to `true`.
    """
    is_system_attribute: bool = pydantic.Field(
        alias="is_system_attribute",
    )
    """
    `true` if this is an Attio system-defined attribute, `false` if defined by a user or non-Attio system.
    """
    is_unique: bool = pydantic.Field(
        alias="is_unique",
    )
    """
    Whether or not new values for this attribute must be unique. Uniqueness restrictions are only applied to new data and do not apply retroactively to previously created data.
    """
    is_writable: bool = pydantic.Field(
        alias="is_writable",
    )
    """
    Whether or not this attribute can be written to. Can only be false when `is_system_attribute` is `true` (user-defined attributes are always writeable). If `false`, this usually means the attribute is enriched by Attio.
    """
    relationship: typing.Optional[AttributeRelationship] = pydantic.Field(
        alias="relationship",
    )
    """
    If this attribute is related to another attribute, this is an object that includes an `id` property that identifies the other attribute. `null` means no relationship exists. See [the help center](https://attio.com/help/reference/managing-your-data/attributes#relationship-attributes) for more details about relationship attributes.
    """
    title: str = pydantic.Field(
        alias="title",
    )
    """
    A title for the attribute, to be displayed across the app.
    """
    type_: typing_extensions.Literal[
        "actor-reference",
        "checkbox",
        "currency",
        "date",
        "domain",
        "email-address",
        "interaction",
        "location",
        "number",
        "personal-name",
        "phone-number",
        "rating",
        "record-reference",
        "select",
        "status",
        "text",
        "timestamp",
    ] = pydantic.Field(
        alias="type",
    )
    """
    The type of the attribute.
    """
