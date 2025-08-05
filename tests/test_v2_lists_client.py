import pydantic
import pytest

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/lists endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.create(
        data={
            "api_slug": "enterprise_sales",
            "name": "Enterprise Sales",
            "parent_object": "people",
            "workspace_access": "read-and-write",
            "workspace_member_access": [
                {
                    "level": "read-and-write",
                    "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                }
            ],
        }
    )
    try:
        pydantic.TypeAdapter(models.V2ListsCreateResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/lists endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.create(
        data={
            "api_slug": "enterprise_sales",
            "name": "Enterprise Sales",
            "parent_object": "people",
            "workspace_access": "read-and-write",
            "workspace_member_access": [
                {
                    "level": "read-and-write",
                    "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                }
            ],
        }
    )
    try:
        pydantic.TypeAdapter(models.V2ListsCreateResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/lists/{list} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.patch(
        data={
            "api_slug": "enterprise_sales",
            "name": "Enterprise Sales",
            "workspace_access": "read-and-write",
            "workspace_member_access": [
                {
                    "level": "read-and-write",
                    "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                }
            ],
        },
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsPatchResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/lists/{list} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.patch(
        data={
            "api_slug": "enterprise_sales",
            "name": "Enterprise Sales",
            "workspace_access": "read-and-write",
            "workspace_member_access": [
                {
                    "level": "read-and-write",
                    "workspace_member_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                }
            ],
        },
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
    )
    try:
        pydantic.TypeAdapter(models.V2ListsPatchResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_get_200_success_all_params():
    """Tests a GET request to the /v2/lists/{list} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.get(list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0")
    try:
        pydantic.TypeAdapter(models.V2ListsGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_get_200_success_all_params():
    """Tests a GET request to the /v2/lists/{list} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.get(list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0")
    try:
        pydantic.TypeAdapter(models.V2ListsGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params():
    """Tests a GET request to the /v2/lists endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.list()
    try:
        pydantic.TypeAdapter(models.V2ListsListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params():
    """Tests a GET request to the /v2/lists endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.list()
    try:
        pydantic.TypeAdapter(models.V2ListsListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
