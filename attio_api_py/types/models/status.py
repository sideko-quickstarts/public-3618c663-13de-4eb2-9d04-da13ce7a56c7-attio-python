import pydantic
import typing

from .status_id import StatusId


class Status(pydantic.BaseModel):
    """
    Status
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    celebration_enabled: bool = pydantic.Field(
        alias="celebration_enabled",
    )
    """
    Whether arriving at this status triggers a celebration effect in the UI
    """
    id: StatusId = pydantic.Field(
        alias="id",
    )
    is_archived: bool = pydantic.Field(
        alias="is_archived",
    )
    """
    Whether or not to archive the status. See our [archiving guide](/docs/archiving-vs-deleting) for more information on archiving.
    """
    target_time_in_status: typing.Optional[str] = pydantic.Field(
        alias="target_time_in_status",
    )
    """
    Target time for a record to spend in given status expressed as a ISO-8601 duration string
    """
    title: str = pydantic.Field(
        alias="title",
    )
    """
    The title of the status
    """
