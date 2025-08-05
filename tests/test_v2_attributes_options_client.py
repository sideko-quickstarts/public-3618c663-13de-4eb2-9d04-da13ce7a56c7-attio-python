import pydantic
import pytest

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/{target}/{identifier}/attributes/{attribute}/options endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesOptionsCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.options.create(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={"title": "Medium"},
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/{target}/{identifier}/attributes/{attribute}/options endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesOptionsCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.options.create(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={"title": "Medium"},
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/{target}/{identifier}/attributes/{attribute}/options/{option} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesOptionsPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.options.patch(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={"is_archived": False, "title": "Medium"},
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        option="Medium",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsPatchResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/{target}/{identifier}/attributes/{attribute}/options/{option} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesOptionsPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.options.patch(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={"is_archived": False, "title": "Medium"},
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        option="Medium",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsPatchResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_required_only():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/options endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesOptionsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.options.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_required_only():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/options endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesOptionsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.options.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/options endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesOptionsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.options.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/options endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesOptionsListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.options.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesOptionsListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
