import pydantic


class V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj14OptionId(
    pydantic.BaseModel
):
    """
    V2ListsEntriesQueryCreateResponseDataItemEntryValuesAdditionalPropsItemObj14OptionId
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attribute_id: str = pydantic.Field(
        alias="attribute_id",
    )
    """
    The ID of the attribute
    """
    object_id: str = pydantic.Field(
        alias="object_id",
    )
    """
    The ID of the object
    """
    option_id: str = pydantic.Field(
        alias="option_id",
    )
    """
    The ID of the select option
    """
    workspace_id: str = pydantic.Field(
        alias="workspace_id",
    )
    """
    The ID of the workspace
    """
