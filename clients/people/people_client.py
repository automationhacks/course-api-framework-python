from json import dumps
from uuid import uuid4

from clients.base_client import BaseClient
from config import BASE_URI


class PeopleClient(BaseClient):
    def __init__(self):
        super().__init__()

        self.base_url = BASE_URI

    def create_person(self, body=None):
        """
        Create a person from the given body, or one with a unique last name if there is no body

        :return: tuple of the last name sent and the response
        """
        if body is None:
            body = {'fname': 'New', 'lname': f'User {uuid4()}'}

        response = self.request.post(self.base_url, dumps(body), self.headers)
        return body.get('lname'), response

    def read_one_person_by_id(self, person_id):
        return self.request.get(self.__person_url(person_id), self.headers)

    def read_all_persons(self):
        return self.request.get(self.base_url, self.headers)

    def update_person(self, person_id, body):
        return self.request.put(self.__person_url(person_id), dumps(body), self.headers)

    def delete_person(self, person_id):
        return self.request.delete(self.__person_url(person_id), self.headers)

    def __person_url(self, person_id):
        return f'{self.base_url}/{person_id}'
