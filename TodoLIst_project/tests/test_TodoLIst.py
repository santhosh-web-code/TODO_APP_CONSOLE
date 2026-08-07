import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from TodoLIst import __main__ as main_module


@pytest.fixture(autouse=True)
def reset_customers():
    main_module.customers.clear()
    yield
    main_module.customers.clear()


def test_admin_login_works_with_expected_credentials():
    assert main_module.authenticate_admin("admin", "Admin@123") is True
    assert main_module.authenticate_admin("admin", "wrong-password") is False


def test_customer_registration_login_and_update_flow():
    customer = main_module.register_customer("1", "Alice", "alice", "secret")

    assert customer.get_cid() == "1"
    assert main_module.authenticate_customer("alice", "secret") is customer

    updated_customer = main_module.update_customer("1", cname="Alice Smith")
    assert updated_customer.get_cname() == "Alice Smith"

    main_module.delete_customer("1")
    assert main_module.get_customer_by_id("1") is None
