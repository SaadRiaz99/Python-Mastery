# Challenge 03: Python REST API Integration

Build a command-line weather application that talks to a real web API. This
challenge is designed to teach what an API does, how Python sends requests,
how to read responses, and how to handle the things that can go wrong.

## What you will learn

- How a client and server communicate over HTTP.
- What an endpoint, URL, query parameter, header, request, and response are.
- How HTTP methods and status codes describe an operation and its result.
- How to send requests from Python and work with JSON data.
- How to validate API data and handle network and API errors.
- How to separate API, application, and command-line responsibilities.
- How to test API code without depending on a live internet connection.

## The basic idea

Your Python program is the **client**. It sends an HTTP request to an API
**server**. The server processes the request and sends back an HTTP response,
usually containing a status code and JSON data.

```text
Python client -> HTTP request -> API server
Python client <- HTTP response <- API server
```

For example, the app looks up a city to get its coordinates, then sends those
coordinates to a weather endpoint. The weather endpoint returns forecast data
as JSON.

## Project: Weather API Explorer

Use the free Open-Meteo APIs. These endpoints do not require an API key, so you
can focus on learning HTTP and Python before adding authentication.

### Endpoints to explore

City search:

```text
GET https://geocoding-api.open-meteo.com/v1/search
```

Try these query parameters:

```text
name=London
count=5
language=en
format=json
```

Weather forecast:

```text
GET https://api.open-meteo.com/v1/forecast
```

Try these query parameters after looking up a city's latitude and longitude:

```text
latitude=<latitude>
longitude=<longitude>
current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code
daily=temperature_2m_max,temperature_2m_min
timezone=auto
```

The angle-bracket values are placeholders. Pass parameters as a Python
dictionary rather than manually joining user input into a URL.

## Build it in stages

### 1. Explore an API response

Before writing the app, make a request to the city-search endpoint using
Python's `requests` package.

```python
import requests

response = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": "London", "count": 5},
    timeout=10,
)
```

Inspect `response.status_code`, `response.headers`, and the JSON returned by
`response.json()`. Identify the result list and the fields containing a city's
name, country, latitude, and longitude.

### 2. Implement city search

Write a function that accepts a city name and returns a useful list of matching
cities. Each result should include the city name, country, latitude, and
longitude.

Requirements:

- Strip whitespace and reject an empty city name.
- Pass user input through the `params` argument.
- Set a finite request timeout.
- Check for an unsuccessful HTTP response before using its data.
- Handle a valid search with no matching cities.
- Validate that the JSON has the fields your app needs.

### 3. Implement a forecast lookup

Let the user choose a search result, then request its forecast using the
coordinates. Return a clean Python dictionary containing:

- City and country.
- Current temperature, humidity, wind speed, and weather code.
- The forecast date and daily minimum and maximum temperatures.

Do not make the user of your functions dig through the full raw API response.
Extract and return only the fields the app needs.

### 4. Add a command-line menu

Build a menu that lets a user search for a city, select a result, view its
forecast, and search again or quit. Show a helpful message when a search has no
results.

Example display (actual values will vary):

```text
Weather for London, United Kingdom
Current temperature: 14.2 °C
Humidity: 72%
Wind speed: 10.1 km/h
Today's high: 16.0 °C
Today's low: 11.4 °C
```

## Concepts to understand and explain

Write a short explanation in your own words for each item as you work:

- **API:** a defined way for programs to exchange data or request actions.
- **Endpoint:** a URL for a particular resource or operation.
- **HTTP method:** the kind of operation requested. `GET` reads data; `POST`
  commonly creates data; `PUT` or `PATCH` updates it; `DELETE` removes it.
- **Query parameters:** values added to a URL to filter or configure a request.
- **Headers:** metadata sent with a request or response, such as content type
  or an authorization token.
- **JSON:** a common text format for structured data; Python's JSON response
  is commonly represented by dictionaries and lists.
- **Status code:** a number describing the result, such as `200` for success,
  `404` for a missing resource, or `500` for a server error.
- **Authentication:** how an API verifies a caller. Some APIs use API keys or
  tokens; this weather API does not require one.

Be able to trace one request from the user's city input through geocoding,
coordinate selection, forecast lookup, JSON parsing, and final display.

## Organize your code

Keep network calls separate from user interaction. One possible layout:

```text
third_challenge/
    README.md
    main.py
    weather_client.py
    test_weather_client.py
```

Suggested responsibilities:

- `weather_client.py`: make HTTP requests, check responses, validate and
  normalize API data.
- `main.py`: prompt the user, call the client, and display results.
- `test_weather_client.py`: test success and failure cases without live
  requests.

Suggested function names (choose your own signatures):

```python
def search_cities(city_name):
    pass

def get_forecast(latitude, longitude):
    pass
```

You may use `requests`, which is already listed in the repository's
`requirements.txt`. If it is not installed in your Python environment, install
it with `python -m pip install requests`.

## Error handling requirements

Handle these cases deliberately and show the user a clear message:

- Empty city input or no matching city.
- Connection error, DNS failure, or request timeout.
- An unsuccessful HTTP status code.
- A response that is not valid JSON.
- Missing or incorrectly shaped response fields.
- A user selecting a result that does not exist.

Use a finite timeout on every network request. Do not treat every error as
success or return made-up weather data. Keep detailed error handling near the
API client and keep user-facing messages understandable.

## Testing requirements

Write tests for at least:

- A successful city search and forecast response.
- A city search with no results.
- An HTTP error or connection timeout.
- A malformed response missing a required field.
- Invalid user input or an invalid result selection.

Tests should not depend on Open-Meteo being online. Mock `requests.get` and
provide small example responses so the same tests work offline.

## Optional extensions

Complete these after the main app works:

1. **Headers and API keys:** Try a different API that requires a key. Read the
   key from an environment variable; do not put real keys in source code or
   commit them.
2. **Pagination:** Explore an API that returns results in pages. Fetch a
   second page only when the response indicates more results are available.
3. **Rate limits and retries:** Learn how an API communicates rate limits.
   Retry only appropriate temporary failures, with a limit and a delay.
4. **Caching:** Reuse a recent forecast for the same coordinates instead of
   immediately making the same request again.
5. **Async requests:** Compare a synchronous `requests` implementation with an
   async client such as `httpx`.
6. **Build your own API:** Use FastAPI to create a small local `/cities` and
   `/weather` API. Practise `GET`, `POST`, `PUT`, and `DELETE`, request-body
   validation, response codes, and interactive API docs. Your client can then
   call your own server.

## Completion checklist

- [ ] I can explain the client/server request-response flow.
- [ ] I can inspect an endpoint and identify its parameters and JSON fields.
- [ ] I can search for a city and use its coordinates in a second request.
- [ ] I set timeouts and handle HTTP, network, JSON, and input errors.
- [ ] My API client returns clean data and does not print prompts.
- [ ] My tests use mocked responses and pass without internet access.
- [ ] I can explain what each HTTP method and status code means in my app.

## Evaluation — 40 marks

| Criteria | Marks |
| --- | ---: |
| Request construction and API understanding | 10 |
| JSON parsing and useful forecast output | 10 |
| Error handling and input validation | 10 |
| Code organization and offline tests | 10 |
| **Total** | **40** |

## Run

From this directory, run:

```bash
python main.py
```

Start by making one request and inspecting its response. Build one feature at a
time, test failure cases as well as successful calls, and write down what you
learn about how Python integrates with an API.
