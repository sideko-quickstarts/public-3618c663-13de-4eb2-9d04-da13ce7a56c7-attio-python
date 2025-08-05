import pydantic
import pytest

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/lists/{list}/entries/query endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2ListsEntriesQueryCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.lists.entries.query.create(
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        filter={"name": "Ada Lovelace"},
        limit=500.0,
        offset=0.0,
        sorts=[{"attribute": "string", "direction": "asc"}],
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesQueryCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/lists/{list}/entries/query endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2ListsEntriesQueryCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.lists.entries.query.create(
        list_="33ebdbe9-e529-47c9-b894-0ba25e9c15c0",
        filter={"name": "Ada Lovelace"},
        limit=500.0,
        offset=0.0,
        sorts=[{"attribute": "string", "direction": "asc"}],
    )
    try:
        pydantic.TypeAdapter(models.V2ListsEntriesQueryCreateResponse).validate_python(
            response
        )
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
