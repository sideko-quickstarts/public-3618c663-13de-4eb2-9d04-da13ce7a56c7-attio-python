import pydantic
import pytest

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/{target}/{identifier}/attributes endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.create(
        data={
            "api_slug": "my-attribute",
            "config": {
                "currency": {"default_currency_code": "USD", "display_type": "symbol"},
                "record_reference": {"allowed_objects": ["people"]},
            },
            "default_value": {"template": "current-user", "type_": "dynamic"},
            "description": "Lorem ipsum",
            "is_multiselect": True,
            "is_required": True,
            "is_unique": True,
            "title": "Your Attribute",
            "type_": "text",
        },
        identifier="97052eb9-e65e-443f-a297-f2d9a4a7f795",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/{target}/{identifier}/attributes endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.create(
        data={
            "api_slug": "my-attribute",
            "config": {
                "currency": {"default_currency_code": "USD", "display_type": "symbol"},
                "record_reference": {"allowed_objects": ["people"]},
            },
            "default_value": {"template": "current-user", "type_": "dynamic"},
            "description": "Lorem ipsum",
            "is_multiselect": True,
            "is_required": True,
            "is_unique": True,
            "title": "Your Attribute",
            "type_": "text",
        },
        identifier="97052eb9-e65e-443f-a297-f2d9a4a7f795",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/{target}/{identifier}/attributes/{attribute} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.patch(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={
            "api_slug": "my-attribute",
            "config": {
                "currency": {"default_currency_code": "USD", "display_type": "symbol"},
                "record_reference": {"allowed_objects": ["people"]},
            },
            "default_value": {"template": "current-user", "type_": "dynamic"},
            "description": "Lorem ipsum",
            "is_archived": False,
            "is_required": True,
            "is_unique": True,
            "title": "Your Attribute",
        },
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesPatchResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/{target}/{identifier}/attributes/{attribute} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.patch(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        data={
            "api_slug": "my-attribute",
            "config": {
                "currency": {"default_currency_code": "USD", "display_type": "symbol"},
                "record_reference": {"allowed_objects": ["people"]},
            },
            "default_value": {"template": "current-user", "type_": "dynamic"},
            "description": "Lorem ipsum",
            "is_archived": False,
            "is_required": True,
            "is_unique": True,
            "title": "Your Attribute",
        },
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesPatchResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_get_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.get(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_get_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes/{attribute} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.get(
        attribute="41252299-f8c7-4b5e-99c9-4ff8321d2f96",
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_required_only():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.list(
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        limit=10,
        offset=5,
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_required_only():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.list(
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        limit=10,
        offset=5,
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2AttributesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.attributes.list(
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        limit=10,
        offset=5,
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params():
    """Tests a GET request to the /v2/{target}/{identifier}/attributes endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2AttributesListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.attributes.list(
        identifier="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        target="lists",
        limit=10,
        offset=5,
        show_archived=True,
    )
    try:
        pydantic.TypeAdapter(models.V2AttributesListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
