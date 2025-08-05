import pydantic
import typing
import typing_extensions


class V2ObjectsRecordsQueryCreateBodySortsItemObj1(typing_extensions.TypedDict):
    """
    Sort by path
    """

    direction: typing_extensions.Required[typing_extensions.Literal["asc", "desc"]]
    """
    The direction to sort the results by.
    """

    field: typing_extensions.NotRequired[str]
    """
    Which field on the value to sort by e.g. "last_name" on a name value.
    """

    path: typing_extensions.Required[typing.List[typing.List[typing.Union[str, str]]]]
    """
    You may use the `path` property to traverse record reference attributes and parent records on list entries. `path` accepts an array of tuples where the first element of each tuple is the slug or ID of a list/object, and the second element is the slug or ID of an attribute on that list/object. The first element of the first tuple must correspond to the list or object that you are querying. For example, if you wanted to sort by the name of the parent record (a company) on a list with the slug "sales", you would pass the value `[['sales', 'parent_record'], ['companies', 'name']]`.
    """


class _SerializerV2ObjectsRecordsQueryCreateBodySortsItemObj1(pydantic.BaseModel):
    """
    Serializer for V2ObjectsRecordsQueryCreateBodySortsItemObj1 handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    direction: typing_extensions.Literal["asc", "desc"] = pydantic.Field(
        alias="direction",
    )
    field: typing.Optional[str] = pydantic.Field(alias="field", default=None)
    path: typing.List[typing.List[typing.Union[str, str]]] = pydantic.Field(
        alias="path",
    )
