from clients.base_client import BaseClient
from config import COVID_TRACKER_HOST


class CovidClient(BaseClient):
    def __init__(self):
        super().__init__()

        self.base_url = COVID_TRACKER_HOST
        self.headers = {'Accept': 'text/xml'}

    def read_latest_summary(self):
        return self.request.get(f'{self.base_url}/api/v1/summary/latest', self.headers)
