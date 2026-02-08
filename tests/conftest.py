"""Shared fixtures for API tests."""

import sys
import os
import pytest

# Ensure the project root is on the path so `config` and `api` are importable.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from api import SubmissionsAPI, UsersAPI, TeamsAPI


@pytest.fixture
def submissions_api():
    return SubmissionsAPI()


@pytest.fixture
def users_api():
    return UsersAPI()


@pytest.fixture
def teams_api():
    return TeamsAPI()
