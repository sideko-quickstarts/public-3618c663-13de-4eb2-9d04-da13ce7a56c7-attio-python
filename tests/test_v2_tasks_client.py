import pydantic
import pytest
import typing

from attio_api_py import AsyncClient, Client
from attio_api_py.environment import Environment
from attio_api_py.types import models


def test_create_200_success_all_params():
    """Tests a POST request to the /v2/tasks endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2TasksCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.tasks.create(
        data={
            "assignees": [
                {
                    "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    "referenced_actor_type": "workspace-member",
                }
            ],
            "content": "Follow up on current software solutions",
            "deadline_at": "2023-01-01T15:00:00.000000000Z",
            "format": "plaintext",
            "is_completed": False,
            "linked_records": [
                {
                    "target_object": "people",
                    "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
                }
            ],
        }
    )
    try:
        pydantic.TypeAdapter(models.V2TasksCreateResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_create_200_success_all_params():
    """Tests a POST request to the /v2/tasks endpoint.

    Operation: create
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2TasksCreateResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.tasks.create(
        data={
            "assignees": [
                {
                    "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    "referenced_actor_type": "workspace-member",
                }
            ],
            "content": "Follow up on current software solutions",
            "deadline_at": "2023-01-01T15:00:00.000000000Z",
            "format": "plaintext",
            "is_completed": False,
            "linked_records": [
                {
                    "target_object": "people",
                    "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
                }
            ],
        }
    )
    try:
        pydantic.TypeAdapter(models.V2TasksCreateResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/tasks/{task_id} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2TasksPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.tasks.patch(
        data={
            "assignees": [
                {
                    "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    "referenced_actor_type": "workspace-member",
                }
            ],
            "deadline_at": "2023-01-01T15:00:00.000000000Z",
            "is_completed": False,
            "linked_records": [
                {
                    "target_object": "people",
                    "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
                }
            ],
        },
        task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04",
    )
    try:
        pydantic.TypeAdapter(models.V2TasksPatchResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params():
    """Tests a PATCH request to the /v2/tasks/{task_id} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2TasksPatchResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.tasks.patch(
        data={
            "assignees": [
                {
                    "referenced_actor_id": "50cf242c-7fa3-4cad-87d0-75b1af71c57b",
                    "referenced_actor_type": "workspace-member",
                }
            ],
            "deadline_at": "2023-01-01T15:00:00.000000000Z",
            "is_completed": False,
            "linked_records": [
                {
                    "target_object": "people",
                    "target_record_id": "3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
                }
            ],
        },
        task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04",
    )
    try:
        pydantic.TypeAdapter(models.V2TasksPatchResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_get_200_success_all_params():
    """Tests a GET request to the /v2/tasks/{task_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2TasksGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.tasks.get(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
    try:
        pydantic.TypeAdapter(models.V2TasksGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_get_200_success_all_params():
    """Tests a GET request to the /v2/tasks/{task_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2TasksGetResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.tasks.get(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
    try:
        pydantic.TypeAdapter(models.V2TasksGetResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_required_only():
    """Tests a GET request to the /v2/tasks endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2TasksListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.tasks.list(
        is_completed=True,
        limit=10,
        linked_object="people",
        linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        offset=5,
        sort="created_at:desc",
    )
    try:
        pydantic.TypeAdapter(models.V2TasksListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_required_only():
    """Tests a GET request to the /v2/tasks endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2TasksListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.tasks.list(
        is_completed=True,
        limit=10,
        linked_object="people",
        linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        offset=5,
        sort="created_at:desc",
    )
    try:
        pydantic.TypeAdapter(models.V2TasksListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_list_200_success_all_params():
    """Tests a GET request to the /v2/tasks endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Synchronous execution

    Response : models.V2TasksListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = client.v2.tasks.list(
        assignee="string",
        is_completed=True,
        limit=10,
        linked_object="people",
        linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        offset=5,
        sort="created_at:desc",
    )
    try:
        pydantic.TypeAdapter(models.V2TasksListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_list_200_success_all_params():
    """Tests a GET request to the /v2/tasks endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
    Mode: Asynchronous execution

    Response : models.V2TasksListResponse

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(oauth_token="API_TOKEN", environment=Environment.MOCK_SERVER)
    response = await client.v2.tasks.list(
        assignee="string",
        is_completed=True,
        limit=10,
        linked_object="people",
        linked_record_id="891dcbfc-9141-415d-9b2a-2238a6cc012d",
        offset=5,
        sort="created_at:desc",
    )
    try:
        pydantic.TypeAdapter(models.V2TasksListResponse).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


def test_delete_200_success_all_params():
    """Tests a DELETE request to the /v2/tasks/{task_id} endpoint.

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
    response = client.v2.tasks.delete(task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04")
    try:
        pydantic.TypeAdapter(typing.Dict[str, typing.Any]).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"


@pytest.mark.asyncio
async def test_await_delete_200_success_all_params():
    """Tests a DELETE request to the /v2/tasks/{task_id} endpoint.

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
    response = await client.v2.tasks.delete(
        task_id="649e34f4-c39a-4f4d-99ef-48a36bef8f04"
    )
    try:
        pydantic.TypeAdapter(typing.Dict[str, typing.Any]).validate_python(response)
        is_valid_response_schema = True
    except pydantic.ValidationError:
        is_valid_response_schema = False
    assert is_valid_response_schema, "failed response type check"
