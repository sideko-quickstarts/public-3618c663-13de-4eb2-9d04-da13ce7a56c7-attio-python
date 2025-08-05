import pydantic
import typing

from .object_id import ObjectId


class Object(pydantic.BaseModel):
    """
    Object
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    api_slug: typing.Optional[str] = pydantic.Field(
        alias="api_slug",
    )
    """
    A unique, human-readable slug to access the object through URLs and API calls. Formatted in snake case.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the object was created.
    """
    id: ObjectId = pydantic.Field(
        alias="id",
    )
    plural_noun: typing.Optional[str] = pydantic.Field(
        alias="plural_noun",
    )
    """
    The plural form of the object's name.
    """
    singular_noun: typing.Optional[str] = pydantic.Field(
        alias="singular_noun",
    )
    """
    The singular form of the object's name.
    """
