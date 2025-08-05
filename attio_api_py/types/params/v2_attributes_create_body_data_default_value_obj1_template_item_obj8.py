import pydantic
import typing
import typing_extensions

from .v2_attributes_create_body_data_default_value_obj1_template_item_obj8_slug_or_id_of_matching_attribute_item_obj0 import (
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj0,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj0,
)
from .v2_attributes_create_body_data_default_value_obj1_template_item_obj8_slug_or_id_of_matching_attribute_item_obj1 import (
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1,
)
from .v2_attributes_create_body_data_default_value_obj1_template_item_obj8_slug_or_id_of_matching_attribute_item_obj2 import (
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj2,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj2,
)
from .v2_attributes_create_body_data_default_value_obj1_template_item_obj8_slug_or_id_of_matching_attribute_item_obj3 import (
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj3,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj3,
)
from .v2_attributes_create_body_data_default_value_obj1_template_item_obj8_slug_or_id_of_matching_attribute_item_obj4 import (
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4,
    _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4,
)


class V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8(
    typing_extensions.TypedDict
):
    """
    V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8
    """

    attr_slug_or_id_of_matching_attribute: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj0,
                V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1,
                V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj2,
                V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj3,
                V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4,
            ]
        ]
    ]
    """
    In addition to referencing records directly by record ID, you may also reference by a matching attribute of your choice. For example, if you want to add a reference to the person record with email "alice@website.com", you should pass a value with `target_object` set to `"people"` and `email_addresses` set to `[{email_address:"alice@website.com"}]`. The key should be the slug or ID of the matching attribute you would like to use and the value should be an array containing a single value of the appropriate attribute type (as specified below). Matching on multiple values is not currently supported. Matching attributes must be unique. This process is similar to how you use the `matching_attribute` query param in Attio's [assert endpoints](/rest-api/endpoint-reference/records/assert-a-record).
    """

    target_object: typing_extensions.Required[str]
    """
    A UUID or slug to identify the object that the referenced record belongs to.
    """


class _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8(
    pydantic.BaseModel
):
    """
    Serializer for V2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    attr_slug_or_id_of_matching_attribute: typing.List[
        typing.Union[
            _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj0,
            _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj1,
            _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj2,
            _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj3,
            _SerializerV2AttributesCreateBodyDataDefaultValueObj1TemplateItemObj8SlugOrIdOfMatchingAttributeItemObj4,
        ]
    ] = pydantic.Field(
        alias="[slug_or_id_of_matching_attribute]",
    )
    target_object: str = pydantic.Field(
        alias="target_object",
    )
