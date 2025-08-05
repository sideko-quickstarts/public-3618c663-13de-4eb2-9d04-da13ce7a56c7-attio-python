import pydantic
import typing
import typing_extensions


class V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj13CreatedByActor(
    pydantic.BaseModel
):
    """
    The actor that created this value.
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    """
    An ID to identify the actor.
    """
    type_: typing.Optional[
        typing_extensions.Literal["api-token", "app", "system", "workspace-member"]
    ] = pydantic.Field(alias="type", default=None)
    """
    The type of actor. [Read more information on actor types here](/docs/actors).
    """
