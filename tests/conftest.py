import logging
from uuid import uuid4

import pytest
import requests
from assertpy import assert_that

from clients.covid.covid_client import CovidClient
from clients.people.people_client import PeopleClient
from tests.helpers.people_helpers import search_created_user_in
from utils.file_reader import read_file


@pytest.fixture(scope='session')
def logger():
    return logging.getLogger('tests')


@pytest.fixture(scope='session')
def people_client():
    return PeopleClient()


@pytest.fixture(scope='session')
def covid_client():
    return CovidClient()


@pytest.fixture
def create_data():
    payload = read_file('create_person.json')
    payload['lname'] = f'Olabini {uuid4()}'
    return payload


@pytest.fixture
def new_person(people_client):
    """Factory which creates a person, returns it as stored by the API and deletes it after the test"""
    created_ids = []

    def create(body=None):
        last_name, response = people_client.create_person(body)
        assert_that(response.status_code, description='Person not created').is_equal_to(
            requests.codes.no_content)

        # The API doesn't return the created person, so look it up
        person = search_created_user_in(people_client.read_all_persons().as_dict, last_name)
        assert_that(person, description=f'{last_name} missing after create').is_not_none()
        created_ids.append(person['person_id'])
        return person

    yield create

    for person_id in created_ids:
        people_client.delete_person(person_id)
