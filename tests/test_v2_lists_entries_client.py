import pydantic
import pytest
import typing

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_update_1_200_success_all_params():
    """Tests a PUT request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: update_1
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsEntriesUpdate1Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.update_1(
        data={"entry_values": {}},
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesUpdate1Response).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_update_1_200_success_all_params():
    """Tests a PUT request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: update_1
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsEntriesUpdate1Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.update_1(
        data={"entry_values": {}},
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesUpdate1Response).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_update_200_success_all_params():
    """Tests a PUT request to the /v2/lists/{list}/entries endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsEntriesUpdateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.update(
        data={
            "entry_values": {},
            "parent_object": "string",
            "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
        },
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesUpdateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_update_200_success_all_params():
    """Tests a PUT request to the /v2/lists/{list}/entries endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsEntriesUpdateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.update(
        data={
            "entry_values": {},
            "parent_object": "string",
            "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
        },
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesUpdateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/lists/{list}/entries endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsEntriesCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.create(
        data={
            "entry_values": {},
            "parent_object": "string",
            "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
        },
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/lists/{list}/entries endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsEntriesCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.create(
        data={
            "entry_values": {},
            "parent_object": "string",
            "parent_record_id": "891dcbfc-9141-415d-9b2a-2238a6cc012d",
        },
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsEntriesPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.patch(
        data={"entry_values": {}},
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesPatchResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsEntriesPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.patch(
        data={"entry_values": {}},
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesPatchResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_get_200_success_all_params():
    """Tests a GET request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsEntriesGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.get(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_get_200_success_all_params():
    """Tests a GET request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsEntriesGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.get(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_delete_200_success_all_params():
    """Tests a DELETE request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: delete
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : typing.Dict[str, typing.Any]

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.delete(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156", list_="enterprise_sales"
    )
    try:
        pydantic.TypeAdapter(typing.Dict[str, typing.Any]).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_delete_200_success_all_params():
    """Tests a DELETE request to the /v2/lists/{list}/entries/{entry_id} endpoint.

    Operation: delete
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : typing.Dict[str, typing.Any]

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.delete(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156", list_="enterprise_sales"
    )
    try:
        pydantic.TypeAdapter(typing.Dict[str, typing.Any]).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
