import typing

from attio_api_py.core import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
)
from attio_api_py.resources.v2.lists.entries.attributes import (
    AsyncAttributesClient,
    AttributesClient,
)
from attio_api_py.resources.v2.lists.entries.query import AsyncQueryClient, QueryClient
from attio_api_py.types import models, params


class EntriesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.attributes = AttributesClient(base_client=self._base_client)
        self.query = QueryClient(base_client=self._base_client)

    def delete(
        self,
        *,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a list entry

        Deletes a single list entry by its `entry_id`.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        DELETE /v2/lists/{list}/entries/{entry_id}

        Args:
            entry_id: A UUID identifying the entry to delete.
            list: A UUID or slug identifying the list the entry is in.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.delete(
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156", list_="enterprise_sales"
        )
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesGetResponse:
        """
        Get a list entry

        Gets a single list entry by its `entry_id`.

        Required scopes: `list_entry:read`, `list_configuration:read`.

        GET /v2/lists/{list}/entries/{entry_id}

        Args:
            entry_id: A UUID identifying the entry.
            list: A UUID or slug identifying the list the entry is in.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.get(
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            cast_to=models.V2ListsEntriesGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: params.V2ListsEntriesPatchBodyData,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesPatchResponse:
        """
        Update a list entry (append multiselect values)

        Use this endpoint to update list entries by `entry_id`. If the update payload includes multiselect attributes, the values supplied will be created and prepended to the list of values that already exist (if any). Use the `PUT` endpoint to overwrite or remove multiselect attribute values.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        PATCH /v2/lists/{list}/entries/{entry_id}

        Args:
            data: V2ListsEntriesPatchBodyData
            entry_id: A UUID of the list entry to update.
            list: A UUID or slug of the list the list entry belongs to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.patch(
            data={"entry_values": {}},
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2ListsEntriesCreateBodyData,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesCreateResponse:
        """
        Create an entry (add record to list)

        Adds a record to a list as a new list entry. This endpoint will throw on conflicts of unique attributes. Multiple list entries are allowed for the same parent record

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        POST /v2/lists/{list}/entries

        Args:
            data: V2ListsEntriesCreateBodyData
            list: The UUID or slug identifying the list that the created list entry should belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.create(
            data={
                "entry_values": {},
                "parent_object": "string",
                "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
            },
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesCreateBody
        )
        return self._base_client.request(
            method="POST",
            path=f"/v2/lists/{list_}/entries",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesCreateResponse,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        data: params.V2ListsEntriesUpdateBodyData,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesUpdateResponse:
        """
        Assert a list entry by parent

        Use this endpoint to create or update a list entry for a given parent record. If an entry with the specified parent record is found, that entry will be updated. If no such entry is found, a new entry will be created instead. If there are multiple entries with the same parent record, this endpoint with return the "MULTIPLE_MATCH_RESULTS" error. When writing to multi-select attributes, all values will be either created or deleted as necessary to match the list of values supplied in the request body.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        PUT /v2/lists/{list}/entries

        Args:
            data: V2ListsEntriesUpdateBodyData
            list: A UUID or slug of the list the list entry belongs to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.update(
            data={
                "entry_values": {},
                "parent_object": "string",
                "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
            },
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesUpdateBody
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v2/lists/{list_}/entries",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesUpdateResponse,
            request_options=request_options or default_request_options(),
        )

    def update_1(
        self,
        *,
        data: params.V2ListsEntriesUpdate1BodyData,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesUpdate1Response:
        """
        Update a list entry (overwrite multiselect values)

        Use this endpoint to update list entries by `entry_id`. If the update payload includes multiselect attributes, the values supplied will overwrite/remove the list of values that already exist (if any). Use the `PATCH` endpoint to add multiselect attribute values without removing those value that already exist.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        PUT /v2/lists/{list}/entries/{entry_id}

        Args:
            data: V2ListsEntriesUpdate1BodyData
            entry_id: A UUID of the list entry to update.
            list: A UUID or slug of the list the list entry belongs to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.lists.entries.update_1(
            data={"entry_values": {}},
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesUpdate1Body
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesUpdate1Response,
            request_options=request_options or default_request_options(),
        )


class AsyncEntriesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.attributes = AsyncAttributesClient(base_client=self._base_client)
        self.query = AsyncQueryClient(base_client=self._base_client)

    async def delete(
        self,
        *,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a list entry

        Deletes a single list entry by its `entry_id`.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        DELETE /v2/lists/{list}/entries/{entry_id}

        Args:
            entry_id: A UUID identifying the entry to delete.
            list: A UUID or slug identifying the list the entry is in.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.delete(
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156", list_="enterprise_sales"
        )
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesGetResponse:
        """
        Get a list entry

        Gets a single list entry by its `entry_id`.

        Required scopes: `list_entry:read`, `list_configuration:read`.

        GET /v2/lists/{list}/entries/{entry_id}

        Args:
            entry_id: A UUID identifying the entry.
            list: A UUID or slug identifying the list the entry is in.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.get(
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            cast_to=models.V2ListsEntriesGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: params.V2ListsEntriesPatchBodyData,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesPatchResponse:
        """
        Update a list entry (append multiselect values)

        Use this endpoint to update list entries by `entry_id`. If the update payload includes multiselect attributes, the values supplied will be created and prepended to the list of values that already exist (if any). Use the `PUT` endpoint to overwrite or remove multiselect attribute values.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        PATCH /v2/lists/{list}/entries/{entry_id}

        Args:
            data: V2ListsEntriesPatchBodyData
            entry_id: A UUID of the list entry to update.
            list: A UUID or slug of the list the list entry belongs to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.patch(
            data={"entry_values": {}},
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2ListsEntriesCreateBodyData,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesCreateResponse:
        """
        Create an entry (add record to list)

        Adds a record to a list as a new list entry. This endpoint will throw on conflicts of unique attributes. Multiple list entries are allowed for the same parent record

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        POST /v2/lists/{list}/entries

        Args:
            data: V2ListsEntriesCreateBodyData
            list: The UUID or slug identifying the list that the created list entry should belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.create(
            data={
                "entry_values": {},
                "parent_object": "string",
                "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
            },
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v2/lists/{list_}/entries",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesCreateResponse,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        data: params.V2ListsEntriesUpdateBodyData,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesUpdateResponse:
        """
        Assert a list entry by parent

        Use this endpoint to create or update a list entry for a given parent record. If an entry with the specified parent record is found, that entry will be updated. If no such entry is found, a new entry will be created instead. If there are multiple entries with the same parent record, this endpoint with return the "MULTIPLE_MATCH_RESULTS" error. When writing to multi-select attributes, all values will be either created or deleted as necessary to match the list of values supplied in the request body.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        PUT /v2/lists/{list}/entries

        Args:
            data: V2ListsEntriesUpdateBodyData
            list: A UUID or slug of the list the list entry belongs to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.update(
            data={
                "entry_values": {},
                "parent_object": "string",
                "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
            },
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesUpdateBody
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v2/lists/{list_}/entries",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesUpdateResponse,
            request_options=request_options or default_request_options(),
        )

    async def update_1(
        self,
        *,
        data: params.V2ListsEntriesUpdate1BodyData,
        entry_id: str,
        list_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ListsEntriesUpdate1Response:
        """
        Update a list entry (overwrite multiselect values)

        Use this endpoint to update list entries by `entry_id`. If the update payload includes multiselect attributes, the values supplied will overwrite/remove the list of values that already exist (if any). Use the `PATCH` endpoint to add multiselect attribute values without removing those value that already exist.

        Required scopes: `list_entry:read-write`, `list_configuration:read`.

        PUT /v2/lists/{list}/entries/{entry_id}

        Args:
            data: V2ListsEntriesUpdate1BodyData
            entry_id: A UUID of the list entry to update.
            list: A UUID or slug of the list the list entry belongs to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.lists.entries.update_1(
            data={"entry_values": {}},
            entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
            list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ListsEntriesUpdate1Body
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v2/lists/{list_}/entries/{entry_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ListsEntriesUpdate1Response,
            request_options=request_options or default_request_options(),
        )
