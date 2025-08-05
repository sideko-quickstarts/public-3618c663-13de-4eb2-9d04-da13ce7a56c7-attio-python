import pydantic

from .attribute_relationship_id import AttributeRelationshipId


class AttributeRelationship(pydantic.BaseModel):
    """
    If this attribute is related to another attribute, this is an object that includes an `id` property that identifies the other attribute. `null` means no relationship exists. See [the help center](https://attio.com/help/reference/managing-your-data/attributes#relationship-attributes) for more details about relationship attributes.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: AttributeRelationshipId = pydantic.Field(
        alias="id",
    )
