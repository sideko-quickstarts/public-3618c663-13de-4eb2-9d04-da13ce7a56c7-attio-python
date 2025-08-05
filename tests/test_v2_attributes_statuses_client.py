import pydantic
import pytest

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesStatusesCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.statuses.create(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={
            "celebration_enabled": True,
            "target_time_in_status": "P0Y0M1DT0H0M0S",
            "title": "In Progress",
        },
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesStatusesCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.statuses.create(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={
            "celebration_enabled": True,
            "target_time_in_status": "P0Y0M1DT0H0M0S",
            "title": "In Progress",
        },
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses/{status} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesStatusesPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.statuses.patch(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={
            "celebration_enabled": True,
            "is_archived": False,
            "target_time_in_status": "P0Y0M1DT0H0M0S",
            "title": "In Progress",
        },
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        status="In Progress",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesPatchResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses/{status} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesStatusesPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.statuses.patch(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={
            "celebration_enabled": True,
            "is_archived": False,
            "target_time_in_status": "P0Y0M1DT0H0M0S",
            "title": "In Progress",
        },
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        status="In Progress",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesPatchResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_required_only():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesStatusesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.statuses.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_required_only():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesStatusesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.statuses.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesStatusesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.statuses.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute}/statuses endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesStatusesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.statuses.list(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesStatusesListResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
