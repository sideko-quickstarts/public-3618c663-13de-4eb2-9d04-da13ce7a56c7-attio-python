import pydantic

from .attribute_default_value_obj1_template_item_obj16_option_id import (
    AttributeDefaultValueObj1TemplateItemObj16OptionId,
)


class AttributeDefaultValueObj1TemplateItemObj16Option(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj16Option
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: AttributeDefaultValueObj1TemplateItemObj16OptionId = pydantic.Field(
        alias="id",
    )
    is_archived: bool = pydantic.Field(
        alias="is_archived",
    )
    """
    Whether or not to archive the select option. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
    """
    title: str = pydantic.Field(
        alias="title",
    )
    """
    The title of the select option
    """
