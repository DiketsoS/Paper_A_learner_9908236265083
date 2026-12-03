import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE_URL = "https://example.invalid"
API_TOKEN = None
TIMEOUT = 10


def send_request(method, endpoint, data=None):
    url = BASE_URL + endpoint

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    if API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"

    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")

    request = Request(
        url,
        data=body,
        headers=headers,
        method=method
    )

    try:
        with urlopen(request, timeout=TIMEOUT) as response:
            response_data = response.read().decode("utf-8")

            if response_data:
                return json.loads(response_data)

            return {"message": "Request successful"}

    except HTTPError as error:
        return {"error": f"HTTP error: {error.code}"}

    except (URLError, TimeoutError) as error:
        return {"error": f"Connection error: {error}"}

    except json.JSONDecodeError:
        return {"error": "Invalid JSON response"}


def get_learner(learner_id):
    return send_request("GET", f"/api/learner/{learner_id}")


def post_learner(learner_data):
    return send_request("POST", "/api/learner", learner_data)


def put_learner(learner_id, learner_data):
    return send_request(
        "PUT",
        f"/api/learner/{learner_id}",
        learner_data
    )


def delete_learner(learner_id):
    return send_request("DELETE", f"/api/learner/{learner_id}")
