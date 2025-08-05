import pydantic
import typing
import typing_extensions

from .v2_lists_entries_query_create_body_sorts_item_obj0 import (
    V2ListsEntriesQueryCreateBodySortsItemObj0,
    _SerializerV2ListsEntriesQueryCreateBodySortsItemObj0,
)
from .v2_lists_entries_query_create_body_sorts_item_obj1 import (
    V2ListsEntriesQueryCreateBodySortsItemObj1,
    _SerializerV2ListsEntriesQueryCreateBodySortsItemObj1,
)


class V2ListsEntriesQueryCreateBody(typing_extensions.TypedDict):
    """
    V2ListsEntriesQueryCreateBody
    """

    filter: typing_extensions.NotRequired[typing.Dict[str, typing.Any]]
    """
    An object used to filter results to a subset of results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting).
    """

    limit: typing_extensions.NotRequired[float]
    """
    The maximum number of results to return. Defaults to 500. See the [full guide to pagination here](/rest-api/how-to/pagination).
    """

    offset: typing_extensions.NotRequired[float]
    """
    The number of results to skip over before returning. Defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
    """

    sorts: typing_extensions.NotRequired[
        typing.List[
            typing.Union[
                V2ListsEntriesQueryCreateBodySortsItemObj0,
                V2ListsEntriesQueryCreateBodySortsItemObj1,
            ]
        ]
    ]
    """
    An object used to sort results. See the [full guide to filtering and sorting here](/rest-api/how-to/filtering-and-sorting).
    """


class _SerializerV2ListsEntriesQueryCreateBody(pydantic.BaseModel):
    """
    Serializer for V2ListsEntriesQueryCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    filter: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(
        alias="filter", default=None
    )
    limit: typing.Optional[float] = pydantic.Field(alias="limit", default=None)
    offset: typing.Optional[float] = pydantic.Field(alias="offset", default=None)
    sorts: typing.Optional[
        typing.List[
            typing.Union[
                _SerializerV2ListsEntriesQueryCreateBodySortsItemObj0,
                _SerializerV2ListsEntriesQueryCreateBodySortsItemObj1,
            ]
        ]
    ] = pydantic.Field(alias="sorts", default=None)
