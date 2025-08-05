import pydantic
import typing
import typing_extensions


class AttributeDefaultValueObj0(pydantic.BaseModel):
    """
    AttributeDefaultValueObj0
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    template: typing.Union[typing_extensions.Literal["current-user"], str, str] = (
        pydantic.Field(
            alias="template",
        )
    )
    type_: typing_extensions.Literal["dynamic"] = pydantic.Field(
        alias="type",
    )
