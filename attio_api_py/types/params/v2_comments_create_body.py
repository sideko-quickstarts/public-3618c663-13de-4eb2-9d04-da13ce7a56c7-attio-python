import pydantic
import typing
import typing_extensions

from .v2_comments_create_body_data_obj0 import (
    V2CommentsCreateBodyDataObj0,
    _SerializerV2CommentsCreateBodyDataObj0,
)
from .v2_comments_create_body_data_obj1 import (
    V2CommentsCreateBodyDataObj1,
    _SerializerV2CommentsCreateBodyDataObj1,
)
from .v2_comments_create_body_data_obj2 import (
    V2CommentsCreateBodyDataObj2,
    _SerializerV2CommentsCreateBodyDataObj2,
)


class V2CommentsCreateBody(typing_extensions.TypedDict):
    """
    V2CommentsCreateBody
    """

    data: typing_extensions.Required[
        typing.Union[
            V2CommentsCreateBodyDataObj0,
            V2CommentsCreateBodyDataObj1,
            V2CommentsCreateBodyDataObj2,
        ]
    ]


class _SerializerV2CommentsCreateBody(pydantic.BaseModel):
    """
    Serializer for V2CommentsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    data: typing.Union[
        _SerializerV2CommentsCreateBodyDataObj0,
        _SerializerV2CommentsCreateBodyDataObj1,
        _SerializerV2CommentsCreateBodyDataObj2,
    ] = pydantic.Field(
        alias="data",
    )
