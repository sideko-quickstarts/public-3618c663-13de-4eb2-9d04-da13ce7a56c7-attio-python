import typing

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
from attio_api_py.types import models, params


class WebhooksClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self,
        *,
        webhook_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a webhook

        Delete a webhook by ID.

        Required scopes: `webhook:read-write`.

        DELETE /v2/webhooks/{webhook_id}

        Args:
            webhook_id: A UUID identifying the webhook to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.webhooks.delete(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/v2/webhooks/{webhook_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksListResponse:
        """
        List webhooks

        Get all of the webhooks in your workspace.

        Required scopes: `webhook:read`.

        GET /v2/webhooks

        Args:
            limit: The maximum number of results to return, between 10 and 100, defaults to 10. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning, defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.webhooks.list(limit=10, offset=5)
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(offset, type_utils.NotGiven):
            encode_query_param(
                _query,
                "offset",
                to_encodable(item=offset, dump_with=int),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/v2/webhooks",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2WebhooksListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        webhook_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksGetResponse:
        """
        Get a webhook

        Get a single webhook.

        Required scopes: `webhook:read`.

        GET /v2/webhooks/{webhook_id}

        Args:
            webhook_id: A UUID which identifies the webhook.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.webhooks.get(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v2/webhooks/{webhook_id}",
            auth_names=["oauth2"],
            cast_to=models.V2WebhooksGetResponse,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: params.V2WebhooksPatchBodyData,
        webhook_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksPatchResponse:
        """
        Update a webhook

        Update a webhook and associated subscriptions.

        Required scopes: `webhook:read-write`.

        PATCH /v2/webhooks/{webhook_id}

        Args:
            data: V2WebhooksPatchBodyData
            webhook_id: A UUID which identifies the webhook.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.webhooks.patch(
            data={"target_url": "https://example.com/webhook"},
            webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2WebhooksPatchBody
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v2/webhooks/{webhook_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2WebhooksPatchResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: params.V2WebhooksCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksCreateResponse:
        """
        Create a webhook

        Create a webhook and associated subscriptions.

        Required scopes: `webhook:read-write`.

        POST /v2/webhooks

        Args:
            data: V2WebhooksCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.v2.webhooks.create(
            data={
                "subscriptions": [
                    {
                        "event_type": "note.created",
                        "filter": {
                            "attr_or": [
                                {
                                    "field": "string",
                                    "operator": "equals",
                                    "value": "string",
                                }
                            ]
                        },
                    }
                ],
                "target_url": "https://example.com/webhook",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2WebhooksCreateBody
        )
        return self._base_client.request(
            method="POST",
            path="/v2/webhooks",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2WebhooksCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncWebhooksClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self,
        *,
        webhook_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a webhook

        Delete a webhook by ID.

        Required scopes: `webhook:read-write`.

        DELETE /v2/webhooks/{webhook_id}

        Args:
            webhook_id: A UUID identifying the webhook to delete.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.webhooks.delete(
            webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553"
        )
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/v2/webhooks/{webhook_id}",
            auth_names=["oauth2"],
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksListResponse:
        """
        List webhooks

        Get all of the webhooks in your workspace.

        Required scopes: `webhook:read`.

        GET /v2/webhooks

        Args:
            limit: The maximum number of results to return, between 10 and 100, defaults to 10. See the [full guide to pagination here](/rest-api/how-to/pagination).
            offset: The number of results to skip over before returning, defaults to 0. See the [full guide to pagination here](/rest-api/how-to/pagination).
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.webhooks.list(limit=10, offset=5)
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(offset, type_utils.NotGiven):
            encode_query_param(
                _query,
                "offset",
                to_encodable(item=offset, dump_with=int),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/v2/webhooks",
            auth_names=["oauth2"],
            query_params=_query,
            cast_to=models.V2WebhooksListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        webhook_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksGetResponse:
        """
        Get a webhook

        Get a single webhook.

        Required scopes: `webhook:read`.

        GET /v2/webhooks/{webhook_id}

        Args:
            webhook_id: A UUID which identifies the webhook.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.webhooks.get(webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v2/webhooks/{webhook_id}",
            auth_names=["oauth2"],
            cast_to=models.V2WebhooksGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: params.V2WebhooksPatchBodyData,
        webhook_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksPatchResponse:
        """
        Update a webhook

        Update a webhook and associated subscriptions.

        Required scopes: `webhook:read-write`.

        PATCH /v2/webhooks/{webhook_id}

        Args:
            data: V2WebhooksPatchBodyData
            webhook_id: A UUID which identifies the webhook.
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.webhooks.patch(
            data={"target_url": "https://example.com/webhook"},
            webhook_id="23e42eaf-323a-41da-b5bb-fd67eebda553",
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2WebhooksPatchBody
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v2/webhooks/{webhook_id}",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2WebhooksPatchResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: params.V2WebhooksCreateBodyData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.V2WebhooksCreateResponse:
        """
        Create a webhook

        Create a webhook and associated subscriptions.

        Required scopes: `webhook:read-write`.

        POST /v2/webhooks

        Args:
            data: V2WebhooksCreateBodyData
            request_options: Additional options to customize the HTTP request

        Returns:
            Success

        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.v2.webhooks.create(
            data={
                "subscriptions": [
                    {
                        "event_type": "note.created",
                        "filter": {
                            "attr_or": [
                                {
                                    "field": "string",
                                    "operator": "equals",
                                    "value": "string",
                                }
                            ]
                        },
                    }
                ],
                "target_url": "https://example.com/webhook",
            }
        )
        ```
        """
        _json = to_encodable(
            item={"data": data}, dump_with=params._SerializerV2WebhooksCreateBody
        )
        return await self._base_client.request(
            method="POST",
            path="/v2/webhooks",
            auth_names=["oauth2"],
            json=_json,
            cast_to=models.V2WebhooksCreateResponse,
            request_options=request_options or default_request_options(),
        )
