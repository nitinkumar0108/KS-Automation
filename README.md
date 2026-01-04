# API Test Automation with Pytest

This project contains automated API tests using pytest for testing REST APIs with JSONPlaceholder.

## Project Structure

```
APITestWithPytest/
├── config/
│   ├── __init__.py
│   └── config.ini          # Configuration file for API endpoints
├── tests/
│   ├── __init__.py
│   ├── test_create_user.py # User creation tests
│   └── test_postuser.py    # Post user data tests
├── utils/
│   ├── __init__.py
│   ├── api_client.py       # HTTP client utilities
│   ├── auth.py             # Authentication utilities
│   └── config_reader.py    # Configuration reader
├── conftest.py             # Pytest fixtures
├── test_login.py           # Login tests
└── .gitignore
```

## Features

- ✅ API client wrapper for GET and POST requests
- ✅ Configuration management with INI files
- ✅ Authentication utilities (bearer token support)
- ✅ Reusable pytest fixtures
- ✅ Clean project structure with package organization

## Prerequisites

- Python 3.12+
- pip

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd APITestWithPytest
```

2. Install dependencies:
```bash
pip install pytest requests configparser
```

## Configuration

Update `config/config.ini` with your API endpoints:

```ini
[api]
base_url = https://jsonplaceholder.typicode.com

[auth]
token_url = https://your-auth-endpoint.com/token
client_id = your_client_id
client_secret = your_secret
```

## Running Tests

Run all tests:
```bash
pytest
```

Run with verbose output:
```bash
pytest -v
```

Run specific test file:
```bash
pytest tests/test_create_user.py
```

Run with test coverage:
```bash
pytest --cov
```

## Test Results

```
✅ 3 passed in 2.31s
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.
