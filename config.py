import os

# Override any of these with environment variables to point the tests at another environment
BASE_URI = os.getenv('PEOPLE_API_URL', 'http://127.0.0.1:5000/api/people').rstrip('/')
COVID_TRACKER_HOST = os.getenv('COVID_TRACKER_HOST', 'http://127.0.0.1:3000').rstrip('/')
REQUEST_TIMEOUT_SECONDS = float(os.getenv('REQUEST_TIMEOUT_SECONDS', '10'))
