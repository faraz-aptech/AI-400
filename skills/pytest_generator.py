"""
Pytest Generator Skill for Claude Code
Technical Skill #3

This skill helps Claude generate pytest test cases for FastAPI applications.
"""

def SKILL_pytest_generator(endpoint_type, path, model_name=None, test_scenario="basic"):
    """
    Generates a pytest test function for a FastAPI endpoint.

    Args:
        endpoint_type (str): Type of endpoint ('GET', 'POST', 'PUT', 'DELETE')
        path (str): URL path for the endpoint
        model_name (str): Name of the model for request/response data
        test_scenario (str): Type of test scenario ('basic', 'error', 'edge_case')

    Returns:
        str: Generated pytest test code
    """

    endpoint_type = endpoint_type.upper()
    path_param = path.replace('{id}', '1') if '{id}' in path else path  # Replace placeholder with sample ID

    if test_scenario == "basic":
        if endpoint_type == 'GET':
            if '1' in path_param:  # Indicates a specific item endpoint
                test_name = f"test_read_{path.split('/')[-1].replace('{id}', '').replace('<id>', '').strip('_')}_success"
                code = f'''def {test_name}(client):
    """
    Test successful retrieval of a specific item.
    """
    response = client.get("{path_param}")

    # Assert the response status code
    assert response.status_code == 200

    # Parse response data
    data = response.json()

    # Add assertions for expected fields
    # assert data["id"] == 1  # Adjust based on expected data
    # assert "title" in data  # Adjust based on your model
'''
            else:
                test_name = f"test_read_{path.strip('/').replace('/', '_')}_list"
                code = f'''def {test_name}(client):
    """
    Test successful retrieval of item list.
    """
    response = client.get("{path_param}")

    # Assert the response status code
    assert response.status_code == 200

    # Parse response data
    data = response.json()

    # Add assertions for expected structure
    # assert isinstance(data, list)  # Expecting a list response
    # assert len(data) >= 0  # At least zero items
'''
        elif endpoint_type == 'POST':
            test_name = f"test_create_{path.strip('/').replace('/', '_').replace('_/', '')}_success"
            code = f'''def {test_name}(client):
    """
    Test successful creation of a new item.
    """
    payload = {{
        # Add required fields for {model_name or 'item'} creation
        "title": "Test Item",
        "description": "Test Description"
    }}

    response = client.post("{path}", json=payload)

    # Assert the response status code
    assert response.status_code == 201

    # Parse response data
    data = response.json()

    # Add assertions for expected fields
    # assert data["id"] is not None
    # assert data["title"] == "Test Item"
'''
        elif endpoint_type == 'PUT':
            test_name = f"test_update_{path.strip('/').replace('{id}', '').replace('<id>', '').strip('_')}_success"
            code = f'''def {test_name}(client):
    """
    Test successful update of an existing item.
    """
    payload = {{
        # Add fields for {model_name or 'item'} update
        "title": "Updated Item"
    }}

    response = client.put("{path_param}", json=payload)

    # Assert the response status code
    assert response.status_code == 200

    # Parse response data
    data = response.json()

    # Add assertions for expected changes
    # assert data["title"] == "Updated Item"
'''
        elif endpoint_type == 'DELETE':
            test_name = f"test_delete_{path.strip('/').replace('{id}', '').replace('<id>', '').strip('_')}_success"
            code = f'''def {test_name}(client):
    """
    Test successful deletion of an item.
    """
    response = client.delete("{path_param}")

    # Assert the response status code
    assert response.status_code == 200

    # Parse response data
    data = response.json()

    # Add assertions for expected success message
    # assert "message" in data
'''
        else:
            raise ValueError("Endpoint type must be GET, POST, PUT, or DELETE")
    elif test_scenario == "error":
        if endpoint_type == 'GET':
            test_name = f"test_read_{path.split('/')[-1].replace('{id}', '').replace('<id>', '').strip('_')}_not_found"
            code = f'''def {test_name}(client):
    """
    Test retrieval of non-existent item (should return 404).
    """
    response = client.get("{path.replace('{id}', '999999') if '{id}' in path else path_param}")

    # Assert the response status code
    assert response.status_code == 404

    # Parse response data
    data = response.json()

    # Add assertions for error details
    # assert "detail" in data
'''

    return code.strip()

def SKILL_pytest_generate_complete_suite(endpoints_config):
    """
    Generate a complete test suite for multiple endpoints.

    Args:
        endpoints_config (list): List of dictionaries with 'type', 'path', and optional 'model' keys

    Returns:
        str: Complete pytest test file content
    """
    imports = '''import pytest
from fastapi.testclient import TestClient
from main import app  # Adjust import based on your app structure


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
'''

    tests = []
    for config in endpoints_config:
        test_func = SKILL_pytest_generator(
            config['type'],
            config['path'],
            config.get('model'),
            config.get('scenario', 'basic')
        )
        tests.append(test_func)

    # Add an error scenario test as well
    for config in endpoints_config:
        if config['type'].upper() in ['GET', 'PUT', 'DELETE'] and ('{id}' in config['path'] or '<id>' in config['path']):
            error_test = SKILL_pytest_generator(
                config['type'],
                config['path'],
                config.get('model'),
                'error'
            )
            tests.append(error_test)

    return imports + "\n\n" + "\n\n".join(tests)

# Example usage:
if __name__ == "__main__":
    endpoints = [
        {"type": "GET", "path": "/tasks"},
        {"type": "GET", "path": "/tasks/{id}"},
        {"type": "POST", "path": "/tasks", "model": "Task"},
        {"type": "PUT", "path": "/tasks/{id}", "model": "Task"},
        {"type": "DELETE", "path": "/tasks/{id}"}
    ]

    test_suite = SKILL_pytest_generate_complete_suite(endpoints)
    print(test_suite)