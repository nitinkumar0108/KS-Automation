# API Test Automation with Pytest

![CI/CD Pipeline](https://github.com/nitinkumar0108/KS-Automation/workflows/CI/CD%20Pipeline/badge.svg)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
![Python](https://img.shields.io/badge/python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12-blue)

This project contains automated API tests using pytest for testing REST APIs with JSONPlaceholder, featuring a complete CI/CD pipeline with GitHub Actions.

## Project Structure

```
APITestWithPytest/
├── .github/
│   └── workflows/
│       ├── ci-cd.yml           # Main CI/CD pipeline
│       ├── manual-test.yml     # Manual test execution
│       └── scheduled-tests.yml # Scheduled daily tests
├── config/
│   ├── __init__.py
│   └── config.ini              # Configuration file for API endpoints
├── tests/
│   ├── __init__.py
│   ├── test_create_user.py     # User creation tests
│   └── test_postuser.py        # Post user data tests
├── utils/
│   ├── __init__.py
│   ├── api_client.py           # HTTP client utilities
│   ├── auth.py                 # Authentication utilities
│   └── config_reader.py        # Configuration reader
├── conftest.py                 # Pytest fixtures
├── test_login.py               # Login tests
├── requirements.txt            # Python dependencies
├── CI-CD-GUIDE.md              # CI/CD documentation
└── .gitignore
```

## Features

- ✅ API client wrapper for GET and POST requests
- ✅ Configuration management with INI files
- ✅ Authentication utilities (bearer token support)
- ✅ Reusable pytest fixtures
- ✅ Clean project structure with package organization
- ✅ **Complete CI/CD pipeline with GitHub Actions**
- ✅ **Automated testing on multiple Python versions (3.9-3.12)**
- ✅ **Code coverage reporting**
- ✅ **Security scanning**
- ✅ **Scheduled daily test execution**
- ✅ **Manual test trigger capability**

## CI/CD Pipeline

This project includes a comprehensive CI/CD setup with GitHub Actions:

### Available Workflows

1. **CI/CD Pipeline** - Automatic testing on push/PR
   - Runs tests on Python 3.9, 3.10, 3.11, 3.12
   - Code quality checks (flake8, black)
   - Security scanning (bandit)
   - Coverage reporting
   - Deploys coverage to GitHub Pages

2. **Manual Test Execution** - Run tests on demand
   - Choose specific test file or run all
   - Select Python version
   - Download test reports

3. **Scheduled Tests** - Daily automated testing
   - Runs every day at 2 AM UTC
   - Creates issues on failure
   - Keeps historical reports

📖 **Detailed CI/CD Documentation**: See [CI-CD-GUIDE.md](CI-CD-GUIDE.md)

### View Test Results

- **GitHub Actions**: Go to the [Actions tab](https://github.com/nitinkumar0108/KS-Automation/actions)
- **Coverage Report**: Visit GitHub Pages (if enabled)
- **Artifacts**: Download from workflow runs

## Prerequisites

- Python 3.12+
- pip

## Installation

1. Clone the repository:
```bash
git clone https://github.com/nitinkumar0108/KS-Automation.git
cd KS-Automation
```

2. Install dependencies:
```bash
pip install -r requirements.txt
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
