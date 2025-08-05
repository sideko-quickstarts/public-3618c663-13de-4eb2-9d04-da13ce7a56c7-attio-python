import pydantic
import typing
import typing_extensions

from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj0 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj0,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj0,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj1 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj1,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj1,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj10 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj10,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj10,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj11 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj11,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj11,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj12 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj12,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj12,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj13 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj13,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj13,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj14 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj15 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj15,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj15,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj16 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj16,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj16,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj17 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj17,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj17,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj18 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj18,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj18,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj2 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj2,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj2,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj3 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj3,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj3,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj4 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj4,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj4,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj5 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj5,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj5,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj6 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj7 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj7,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj7,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj8 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8,
)
from .v2_attributes_patch_body_data_default_value_obj1_template_item_obj9 import (
    V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj9,
    _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj9,
)


class V2AttributesPatchBodyDataDefaultValueObj1(typing_extensions.TypedDict):
    """
    V2AttributesPatchBodyDataDefaultValueObj1
    """

    template: typing_extensions.Required[
        typing.List[
            typing.Union[
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj0,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj1,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj2,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj3,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj4,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj5,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj7,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj9,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj10,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj11,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj12,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj13,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj15,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj16,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj17,
                V2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj18,
            ]
        ]
    ]

    type_: typing_extensions.Required[typing_extensions.Literal["static"]]


class _SerializerV2AttributesPatchBodyDataDefaultValueObj1(pydantic.BaseModel):
    """
    Serializer for V2AttributesPatchBodyDataDefaultValueObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    template: typing.List[
        typing.Union[
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj0,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj1,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj2,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj3,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj4,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj5,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj6,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj7,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj8,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj9,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj10,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj11,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj12,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj13,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj14,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj15,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj16,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj17,
            _SerializerV2AttributesPatchBodyDataDefaultValueObj1TemplateItemObj18,
        ]
    ] = pydantic.Field(
        alias="template",
    )
    type_: typing_extensions.Literal["static"] = pydantic.Field(
        alias="type",
    )
