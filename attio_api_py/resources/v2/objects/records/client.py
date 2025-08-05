import typing

from attio_api_py.core import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
)
from attio_api_py.resources.v2.objects.records.attributes import (
    AsyncAttributesClient,
    AttributesClient,
)
from attio_api_py.resources.v2.objects.records.entries import (
    AsyncEntriesClient,
    EntriesClient,
)
from attio_api_py.resources.v2.objects.records.query import (
    AsyncQueryClient,
    QueryClient,
)
from attio_api_py.types import models, params


class RecordsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.attributes = AttributesClient(base_client=self._base_client)
        self.entries = EntriesClient(base_client=self._base_client)
        self.query = QueryClient(base_client=self._base_client)

    def delete(
        self,
        *,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a record

        Deletes a single record (e.g. a company or person) by ID.

        Required scopes: `object_configuration:read`, `record_permission:read-write`.

        DELETE /v2/objects/{object}/records/{record_id}

        Args:
            object: The UUID or slug of the object the record belongs to.
            record_id: The UUID of the record to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.delete(
            object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
        )
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsGetResponse:
        """
        Get a record

        Gets a single person, company or other record by its `record_id`.

        Required scopes: `record_permission:read`, `object_configuration:read`.

        GET /v2/objects/{object}/records/{record_id}

        Args:
            object: A UUID or slug identifying the object that the record belongs to.
            record_id: A UUID identifying the record.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.get(
            object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
        )
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            cast_to=models.V2ObjectsRecordsGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: params.V2ObjectsRecordsPatchBodyData,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsPatchResponse:
        """
        Update a record (append multiselect values)

        Use this endpoint to update people, companies, and other records by `record_id`. If the update payload includes multiselect attributes, the values supplied will be created and prepended to the list of values that already exist (if any). Use the `PUT` endpoint to overwrite or remove multiselect attribute values.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        PATCH /v2/objects/{object}/records/{record_id}

        Args:
            data: V2ObjectsRecordsPatchBodyData
            object: A UUID or slug of the object the record belongs to.
            record_id: A UUID of the record to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.patch(
            data={"values": {}},
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2ObjectsRecordsCreateBodyData,
        object: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsCreateResponse:
        """
        Create a record

        Creates a new person, company or other record. This endpoint will throw on conflicts of unique attributes. If you would prefer to update records on conflicts, please use the [Assert record endpoint](/rest-api/endpoint-reference/records/assert-a-record) instead.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        POST /v2/objects/{object}/records

        Args:
            data: V2ObjectsRecordsCreateBodyData
            object: The UUID or slug identifying the object the created record should belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.create(data={"values": {}}, object="people")
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsCreateBody
        )
        return self._base_client.request(
            method="POST",
            path=f"/v2/objects/{object}/records",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsCreateResponse,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        data: params.V2ObjectsRecordsUpdateBodyData,
        matching_attribute: str,
        object: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsUpdateResponse:
        """
        Assert a record

        Use this endpoint to create or update people, companies and other records. A matching attribute is used to search for existing records. If a record is found with the same value for the matching attribute, that record will be updated. If no record with the same value for the matching attribute is found, a new record will be created instead. If you would like to avoid matching, please use the [Create record endpoint](/rest-api/endpoint-reference/records/create-a-record).

        If the matching attribute is a multiselect attribute, new values will be added and existing values will not be deleted. For any other multiselect attribute, all values will be either created or deleted as necessary to match the list of supplied values.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        PUT /v2/objects/{object}/records

        Args:
            data: V2ObjectsRecordsUpdateBodyData
            matching_attribute: The ID or slug of the attribute to use to check if a record already exists. The attribute must be unique.
            object: A UUID or slug to identify the object the record should belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.update(
            data={"values": {}},
            matching_attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            object="people",
        )
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "matching_attribute",
            to_encodable(item=matching_attribute, dump_with=str),
            style="form",
            explode=True,
        )
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsUpdateBody
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v2/objects/{object}/records",
            auth_names=["oauth2"],
            query_params=_query,
            json=_json,
            cast_to=models.V2ObjectsRecordsUpdateResponse,
            request_options=request_options or default_request_options(),
        )

    def update_1(
        self,
        *,
        data: params.V2ObjectsRecordsUpdate1BodyData,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsUpdate1Response:
        """
        Update a record (overwrite multiselect values)

        Use this endpoint to update people, companies, and other records by `record_id`. If the update payload includes multiselect attributes, the values supplied will overwrite/remove the list of values that already exist (if any). Use the `PATCH` endpoint to append multiselect values without removing those that already exist.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        PUT /v2/objects/{object}/records/{record_id}

        Args:
            data: V2ObjectsRecordsUpdate1BodyData
            object: A UUID or slug of the object the record belongs to.
            record_id: A UUID of the record to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.objects.records.update_1(
            data={"values": {}},
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsUpdate1Body
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsUpdate1Response,
            request_options=request_options or default_request_options(),
        )


class AsyncRecordsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.attributes = AsyncAttributesClient(base_client=self._base_client)
        self.entries = AsyncEntriesClient(base_client=self._base_client)
        self.query = AsyncQueryClient(base_client=self._base_client)

    async def delete(
        self,
        *,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a record

        Deletes a single record (e.g. a company or person) by ID.

        Required scopes: `object_configuration:read`, `record_permission:read-write`.

        DELETE /v2/objects/{object}/records/{record_id}

        Args:
            object: The UUID or slug of the object the record belongs to.
            record_id: The UUID of the record to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.delete(
            object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
        )
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsGetResponse:
        """
        Get a record

        Gets a single person, company or other record by its `record_id`.

        Required scopes: `record_permission:read`, `object_configuration:read`.

        GET /v2/objects/{object}/records/{record_id}

        Args:
            object: A UUID or slug identifying the object that the record belongs to.
            record_id: A UUID identifying the record.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.get(
            object="people", record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d"
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            cast_to=models.V2ObjectsRecordsGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: params.V2ObjectsRecordsPatchBodyData,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsPatchResponse:
        """
        Update a record (append multiselect values)

        Use this endpoint to update people, companies, and other records by `record_id`. If the update payload includes multiselect attributes, the values supplied will be created and prepended to the list of values that already exist (if any). Use the `PUT` endpoint to overwrite or remove multiselect attribute values.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        PATCH /v2/objects/{object}/records/{record_id}

        Args:
            data: V2ObjectsRecordsPatchBodyData
            object: A UUID or slug of the object the record belongs to.
            record_id: A UUID of the record to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.patch(
            data={"values": {}},
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2ObjectsRecordsCreateBodyData,
        object: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsCreateResponse:
        """
        Create a record

        Creates a new person, company or other record. This endpoint will throw on conflicts of unique attributes. If you would prefer to update records on conflicts, please use the [Assert record endpoint](/rest-api/endpoint-reference/records/assert-a-record) instead.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        POST /v2/objects/{object}/records

        Args:
            data: V2ObjectsRecordsCreateBodyData
            object: The UUID or slug identifying the object the created record should belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.create(data={"values": {}}, object="people")
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v2/objects/{object}/records",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsCreateResponse,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        data: params.V2ObjectsRecordsUpdateBodyData,
        matching_attribute: str,
        object: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsUpdateResponse:
        """
        Assert a record

        Use this endpoint to create or update people, companies and other records. A matching attribute is used to search for existing records. If a record is found with the same value for the matching attribute, that record will be updated. If no record with the same value for the matching attribute is found, a new record will be created instead. If you would like to avoid matching, please use the [Create record endpoint](/rest-api/endpoint-reference/records/create-a-record).

        If the matching attribute is a multiselect attribute, new values will be added and existing values will not be deleted. For any other multiselect attribute, all values will be either created or deleted as necessary to match the list of supplied values.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        PUT /v2/objects/{object}/records

        Args:
            data: V2ObjectsRecordsUpdateBodyData
            matching_attribute: The ID or slug of the attribute to use to check if a record already exists. The attribute must be unique.
            object: A UUID or slug to identify the object the record should belong to.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.update(
            data={"values": {}},
            matching_attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
            object="people",
        )
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "matching_attribute",
            to_encodable(item=matching_attribute, dump_with=str),
            style="form",
            explode=True,
        )
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsUpdateBody
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v2/objects/{object}/records",
            auth_names=["oauth2"],
            query_params=_query,
            json=_json,
            cast_to=models.V2ObjectsRecordsUpdateResponse,
            request_options=request_options or default_request_options(),
        )

    async def update_1(
        self,
        *,
        data: params.V2ObjectsRecordsUpdate1BodyData,
        object: str,
        record_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2ObjectsRecordsUpdate1Response:
        """
        Update a record (overwrite multiselect values)

        Use this endpoint to update people, companies, and other records by `record_id`. If the update payload includes multiselect attributes, the values supplied will overwrite/remove the list of values that already exist (if any). Use the `PATCH` endpoint to append multiselect values without removing those that already exist.

        Required scopes: `record_permission:read-write`, `object_configuration:read`.

        PUT /v2/objects/{object}/records/{record_id}

        Args:
            data: V2ObjectsRecordsUpdate1BodyData
            object: A UUID or slug of the object the record belongs to.
            record_id: A UUID of the record to update.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.objects.records.update_1(
            data={"values": {}},
            object="people",
            record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2ObjectsRecordsUpdate1Body
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v2/objects/{object}/records/{record_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2ObjectsRecordsUpdate1Response,
            request_options=request_options or default_request_options(),
        )
