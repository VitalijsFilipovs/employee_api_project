from core.employee_client import EmployeeApi
import pytest
from config import (
    BASE_URL,
    EMPLOYEE_DATA,
    DEFAULT_FIRST_EMPLOYEE,
    EMPLOYEE_DATA_CHANGE,
    FIRST_ID,
    DEFAULT_STATE_NOT_EXISTING_ID,
)


def test_get_employee():
    api = EmployeeApi(BASE_URL)
    new_employee = api.create_employee(EMPLOYEE_DATA)
    actually_employee = api.get_employee(new_employee['id'])

    EMPLOYEE_DATA.update({"id": new_employee['id']})
    expected_employee = EMPLOYEE_DATA

    assert actually_employee == expected_employee, f"\nExpected: '{expected_employee}'\nGot: '{actually_employee}'"


def test_create_employee():
    api = EmployeeApi(BASE_URL)
    actually_employee = api.create_employee(EMPLOYEE_DATA)

    EMPLOYEE_DATA.update({"id": actually_employee['id']})
    expected_employee = EMPLOYEE_DATA

    assert actually_employee == expected_employee, f"\nExpected: '{expected_employee}'\nGot: '{actually_employee}'"


def test_change_employee():
    api = EmployeeApi(BASE_URL)
    new_employee = api.create_employee(EMPLOYEE_DATA)

    actually_employee = api.change_employee(new_employee['id'], EMPLOYEE_DATA_CHANGE)

    EMPLOYEE_DATA_CHANGE.update({"id": new_employee['id']})
    expected_employee = EMPLOYEE_DATA_CHANGE

    assert actually_employee == expected_employee, f"\nExpected: '{expected_employee}'\nGot: '{actually_employee}'"


def test_delete_and_recreate_all_employees():
    api = EmployeeApi(BASE_URL)
    api.change_employee(FIRST_ID, EMPLOYEE_DATA_CHANGE)
    api.delete_and_recreate_all_employees()

    actually_first_employee = api.get_employee(FIRST_ID)
    assert actually_first_employee == DEFAULT_FIRST_EMPLOYEE, f"\nExpected: '{DEFAULT_FIRST_EMPLOYEE}'\nGot: '{actually_first_employee}'"

    assert_error = False
    try:
        api.get_employee(DEFAULT_STATE_NOT_EXISTING_ID)
    except AssertionError:
        assert_error = True

    if not assert_error:
        pytest.fail(f'User with id "{DEFAULT_STATE_NOT_EXISTING_ID}" exists, he better don\'t next time...')
