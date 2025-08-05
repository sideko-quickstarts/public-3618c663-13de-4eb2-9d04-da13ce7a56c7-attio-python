import pydantic
import typing
import typing_extensions

from .attribute_default_value_obj1_template_item_obj0 import (
    AttributeDefaultValueObj1TemplateItemObj0,
)
from .attribute_default_value_obj1_template_item_obj1 import (
    AttributeDefaultValueObj1TemplateItemObj1,
)
from .attribute_default_value_obj1_template_item_obj10 import (
    AttributeDefaultValueObj1TemplateItemObj10,
)
from .attribute_default_value_obj1_template_item_obj11 import (
    AttributeDefaultValueObj1TemplateItemObj11,
)
from .attribute_default_value_obj1_template_item_obj12 import (
    AttributeDefaultValueObj1TemplateItemObj12,
)
from .attribute_default_value_obj1_template_item_obj13 import (
    AttributeDefaultValueObj1TemplateItemObj13,
)
from .attribute_default_value_obj1_template_item_obj14 import (
    AttributeDefaultValueObj1TemplateItemObj14,
)
from .attribute_default_value_obj1_template_item_obj15 import (
    AttributeDefaultValueObj1TemplateItemObj15,
)
from .attribute_default_value_obj1_template_item_obj16 import (
    AttributeDefaultValueObj1TemplateItemObj16,
)
from .attribute_default_value_obj1_template_item_obj17 import (
    AttributeDefaultValueObj1TemplateItemObj17,
)
from .attribute_default_value_obj1_template_item_obj18 import (
    AttributeDefaultValueObj1TemplateItemObj18,
)
from .attribute_default_value_obj1_template_item_obj2 import (
    AttributeDefaultValueObj1TemplateItemObj2,
)
from .attribute_default_value_obj1_template_item_obj3 import (
    AttributeDefaultValueObj1TemplateItemObj3,
)
from .attribute_default_value_obj1_template_item_obj4 import (
    AttributeDefaultValueObj1TemplateItemObj4,
)
from .attribute_default_value_obj1_template_item_obj5 import (
    AttributeDefaultValueObj1TemplateItemObj5,
)
from .attribute_default_value_obj1_template_item_obj6 import (
    AttributeDefaultValueObj1TemplateItemObj6,
)
from .attribute_default_value_obj1_template_item_obj7 import (
    AttributeDefaultValueObj1TemplateItemObj7,
)
from .attribute_default_value_obj1_template_item_obj8 import (
    AttributeDefaultValueObj1TemplateItemObj8,
)
from .attribute_default_value_obj1_template_item_obj9 import (
    AttributeDefaultValueObj1TemplateItemObj9,
)


class AttributeDefaultValueObj1(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    template: typing.List[
        typing.Union[
            AttributeDefaultValueObj1TemplateItemObj0,
            AttributeDefaultValueObj1TemplateItemObj1,
            AttributeDefaultValueObj1TemplateItemObj2,
            AttributeDefaultValueObj1TemplateItemObj3,
            AttributeDefaultValueObj1TemplateItemObj4,
            AttributeDefaultValueObj1TemplateItemObj5,
            AttributeDefaultValueObj1TemplateItemObj6,
            AttributeDefaultValueObj1TemplateItemObj7,
            AttributeDefaultValueObj1TemplateItemObj8,
            AttributeDefaultValueObj1TemplateItemObj9,
            AttributeDefaultValueObj1TemplateItemObj10,
            AttributeDefaultValueObj1TemplateItemObj11,
            AttributeDefaultValueObj1TemplateItemObj12,
            AttributeDefaultValueObj1TemplateItemObj13,
            AttributeDefaultValueObj1TemplateItemObj14,
            AttributeDefaultValueObj1TemplateItemObj15,
            AttributeDefaultValueObj1TemplateItemObj16,
            AttributeDefaultValueObj1TemplateItemObj17,
            AttributeDefaultValueObj1TemplateItemObj18,
        ]
    ] = pydantic.Field(
        alias="template",
    )
    type_: typing_extensions.Literal["static"] = pydantic.Field(
        alias="type",
    )
