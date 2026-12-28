import logging
from dataclasses import dataclass

import requests

from config import REQUEST_TIMEOUT_SECONDS

logger = logging.getLogger(__name__)


@dataclass
class Response:
    status_code: int
    text: str
    as_dict: object
    headers: dict


class APIRequest:
    def get(self, url, headers=None):
        return self.__send('GET', url, headers=headers)

    def post(self, url, payload, headers):
        return self.__send('POST', url, data=payload, headers=headers)

    def put(self, url, payload, headers):
        return self.__send('PUT', url, data=payload, headers=headers)

    def delete(self, url, headers=None):
        return self.__send('DELETE', url, headers=headers)

    def __send(self, method, url, **kwargs):
        logger.info('%s %s %s', method, url, kwargs.get('data', ''))
        response = requests.request(method, url, timeout=REQUEST_TIMEOUT_SECONDS, **kwargs)
        logger.info('%s in %.0f ms', response.status_code, response.elapsed.total_seconds() * 1000)
        logger.debug('Response body: %s', response.text)
        return self.__get_responses(response)

    def __get_responses(self, response):
        try:
            as_dict = response.json()
        except ValueError:
            as_dict = {}

        return Response(response.status_code, response.text, as_dict, response.headers)
