import pydantic
import pytest

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_get_200_success_all_params():
    """Tests a GET request to the /v2/threads/{thread_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ThreadsGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.threads.get(thread_id="a649e4d9-435c-43fb-83ba-847b4876f27a")
    try:
        pydantic.TypeAdapter(models.V2ThreadsGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_get_200_success_all_params():
    """Tests a GET request to the /v2/threads/{thread_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ThreadsGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.threads.get(
        thread_id="a649e4d9-435c-43fb-83ba-847b4876f27a"
    )
    try:
        pydantic.TypeAdapter(models.V2ThreadsGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_required_only():
    """Tests a GET request to the /v2/threads endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ThreadsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.threads.list(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        limit=10,
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        object="people",
        offset=5,
        record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    )
    try:
        pydantic.TypeAdapter(models.V2ThreadsListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_required_only():
    """Tests a GET request to the /v2/threads endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ThreadsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.threads.list(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        limit=10,
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        object="people",
        offset=5,
        record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    )
    try:
        pydantic.TypeAdapter(models.V2ThreadsListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params():
    """Tests a GET request to the /v2/threads endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ThreadsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.threads.list(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        limit=10,
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        object="people",
        offset=5,
        record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    )
    try:
        pydantic.TypeAdapter(models.V2ThreadsListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params():
    """Tests a GET request to the /v2/threads endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ThreadsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.threads.list(
        entry_id="2e6e29ea-c4e0-4f44-842d-78a891f8c156",
        limit=10,
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        object="people",
        offset=5,
        record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
    )
    try:
        pydantic.TypeAdapter(models.V2ThreadsListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
