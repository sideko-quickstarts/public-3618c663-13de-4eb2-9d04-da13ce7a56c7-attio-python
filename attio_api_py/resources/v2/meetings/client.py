import typing
import typing_extensions

from attio_api_py.core import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
    type_utils,
)
from attio_api_py.types import models


class MeetingsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ends_from: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        participants: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sort: typing.Union[
            typing.Optional[typing_extensions.Literal["start_asc", "start_desc"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        starts_before: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        timezone: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2MeetingsListResponse:
        """
        List meetings

        Lists all meetings in the workspace using a deterministic sort order.

        Required scopes: `meeting:read`, `record_permission:read`.

        GET /v2/meetings

        Args:
            cursor: A pagination cursor used to fetch the next page of meetings. Responses with more meetings will include a cursor for you to use here. If not provided, the first page will be returned.
            ends_from: Use `ends_from` to filter meetings to only those that end after the specified timestamp. `ends_from` is inclusive, meaning that meetings that end at the exact timestamp will be included in results. When evaluating all-day meetings, we filter results from the perspective of a specific timezone (see `timezone` for more information).
            limit: The maximum number of meetings to return. Must be between 1 and 200. Defaults to 50.
            linked_object: The object to filter meetings by. Must be a valid object slug or ID. If provided, linked_record_id must also be provided.
            linked_record_id: Used to filter meetings to only those values that include a specific linked record. Must be a valid record ID. If provided, linked_object must also be provided.
            participants: A comma-separated list of emails to filter meetings by. If provided, meetings will be filtered to only include meetings that include at least one of the provided emails as participants.
            sort: The order in which to sort the meetings. Defaults to start_asc.
            starts_before: Use `starts_before` to filter meetings to only those that start before the specified timestamp. `starts_before` is exclusive, meaning that meetings that start at the exact timestamp will not be included in results. When evaluating all-day meetings, we filter results from the perspective of a specific timezone (see `timezone` for more information).
            timezone: The timezone to use when filtering meetings using `ends_from` and `starts_before`. Defaults to UTC. This property has no effect for non-all-day meetings.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.meetings.list(limit=50)
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(ends_from, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ends_from",
                to_encodable(item=ends_from, dump_with=typing.Optional[str]),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(linked_object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_object",
                to_encodable(item=linked_object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(linked_record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_record_id",
                to_encodable(item=linked_record_id, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(participants, type_utils.NotGiven):
            encode_query_param(
                _query,
                "participants",
                to_encodable(item=participants, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(sort, type_utils.NotGiven):
            encode_query_param(
                _query,
                "sort",
                to_encodable(
                    item=sort,
                    dump_with=typing_extensions.Literal["start_asc", "start_desc"],
                ),
                style="form",
                explode=True,
            )
        if not isinstance(starts_before, type_utils.NotGiven):
            encode_query_param(
                _query,
                "starts_before",
                to_encodable(item=starts_before, dump_with=typing.Optional[str]),
                style="form",
                explode=True,
            )
        if not isinstance(timezone, type_utils.NotGiven):
            encode_query_param(
                _query,
                "timezone",
                to_encodable(item=timezone, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/v2/meetings",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2MeetingsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        meeting_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2MeetingsGetResponse:
        """
        Get a meeting

        Get a single meeting by ID.

        Required scopes: `meeting:read`, `record_permission:read`.

        GET /v2/meetings/{meeting_id}

        Args:
            meeting_id: A UUID which identifies the meeting.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.meetings.get(meeting_id="cb59ab17-ad15-460c-a126-0715617c0853")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/meetings/{meeting_id}",
            auth_names=["oauth2"],
            cast_to=models.V2MeetingsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncMeetingsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ends_from: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_object: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        linked_record_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        participants: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sort: typing.Union[
            typing.Optional[typing_extensions.Literal["start_asc", "start_desc"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        starts_before: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        timezone: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2MeetingsListResponse:
        """
        List meetings

        Lists all meetings in the workspace using a deterministic sort order.

        Required scopes: `meeting:read`, `record_permission:read`.

        GET /v2/meetings

        Args:
            cursor: A pagination cursor used to fetch the next page of meetings. Responses with more meetings will include a cursor for you to use here. If not provided, the first page will be returned.
            ends_from: Use `ends_from` to filter meetings to only those that end after the specified timestamp. `ends_from` is inclusive, meaning that meetings that end at the exact timestamp will be included in results. When evaluating all-day meetings, we filter results from the perspective of a specific timezone (see `timezone` for more information).
            limit: The maximum number of meetings to return. Must be between 1 and 200. Defaults to 50.
            linked_object: The object to filter meetings by. Must be a valid object slug or ID. If provided, linked_record_id must also be provided.
            linked_record_id: Used to filter meetings to only those values that include a specific linked record. Must be a valid record ID. If provided, linked_object must also be provided.
            participants: A comma-separated list of emails to filter meetings by. If provided, meetings will be filtered to only include meetings that include at least one of the provided emails as participants.
            sort: The order in which to sort the meetings. Defaults to start_asc.
            starts_before: Use `starts_before` to filter meetings to only those that start before the specified timestamp. `starts_before` is exclusive, meaning that meetings that start at the exact timestamp will not be included in results. When evaluating all-day meetings, we filter results from the perspective of a specific timezone (see `timezone` for more information).
            timezone: The timezone to use when filtering meetings using `ends_from` and `starts_before`. Defaults to UTC. This property has no effect for non-all-day meetings.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.meetings.list(limit=50)
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(ends_from, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ends_from",
                to_encodable(item=ends_from, dump_with=typing.Optional[str]),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(linked_object, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_object",
                to_encodable(item=linked_object, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(linked_record_id, type_utils.NotGiven):
            encode_query_param(
                _query,
                "linked_record_id",
                to_encodable(item=linked_record_id, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(participants, type_utils.NotGiven):
            encode_query_param(
                _query,
                "participants",
                to_encodable(item=participants, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(sort, type_utils.NotGiven):
            encode_query_param(
                _query,
                "sort",
                to_encodable(
                    item=sort,
                    dump_with=typing_extensions.Literal["start_asc", "start_desc"],
                ),
                style="form",
                explode=True,
            )
        if not isinstance(starts_before, type_utils.NotGiven):
            encode_query_param(
                _query,
                "starts_before",
                to_encodable(item=starts_before, dump_with=typing.Optional[str]),
                style="form",
                explode=True,
            )
        if not isinstance(timezone, type_utils.NotGiven):
            encode_query_param(
                _query,
                "timezone",
                to_encodable(item=timezone, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/v2/meetings",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2MeetingsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        meeting_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2MeetingsGetResponse:
        """
        Get a meeting

        Get a single meeting by ID.

        Required scopes: `meeting:read`, `record_permission:read`.

        GET /v2/meetings/{meeting_id}

        Args:
            meeting_id: A UUID which identifies the meeting.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.meetings.get(meeting_id="cb59ab17-ad15-460c-a126-0715617c0853")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/meetings/{meeting_id}",
            auth_names=["oauth2"],
            cast_to=models.V2MeetingsGetResponse,
            request_options=request_options or default_request_options(),
        )
