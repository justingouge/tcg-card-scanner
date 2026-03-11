# TCG Card Scanner - Backend Testing

This directory contains the testing suite for the TCG Card Scanner backend API.

## Test Structure

```
tests/
├── __init__.py
├── conftest.py              # Pytest fixtures and configuration
├── test_app.py             # API endpoint tests
└── services/               # Service layer tests
    ├── __init__.py
    ├── test_ocr_reader.py
    └── test_card_detector.py
```

## Running Tests

### Prerequisites

Install test dependencies:
```bash
pip install -r requirements.txt
```

### Run All Tests
```bash
python run_tests.py
```

### Run Specific Test Categories
```bash
# Unit tests only
python run_tests.py -m unit

# Integration tests only
python run_tests.py -m integration

# Run tests with coverage
python run_tests.py --cov

# Run specific test file
python run_tests.py tests/test_app.py

# Run specific test function
python run_tests.py tests/test_app.py::test_root_endpoint
```

### Using pytest Directly
```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=. --cov-report=html

# Run only fast tests (skip slow ones)
pytest -m "not slow"
```

## Test Coverage

The project aims for at least 80% code coverage. Coverage reports are generated in:
- Terminal output: `pytest --cov`
- HTML report: `htmlcov/index.html` (after running `pytest --cov --cov-report=html`)

## Writing Tests

### API Tests
Use the `client` fixture in `conftest.py` for testing FastAPI endpoints:

```python
def test_my_endpoint(client):
    response = client.get("/my-endpoint")
    assert response.status_code == 200
```

### Service Tests
Import and test service functions directly:

```python
from services.my_service import my_function

def test_my_function():
    result = my_function(arg1, arg2)
    assert result == expected_value
```

### Fixtures
Common fixtures are defined in `conftest.py`:
- `client`: FastAPI test client
- `sample_image_bytes`: Sample image data for testing

## Test Categories

- **unit**: Fast unit tests that don't require external dependencies
- **integration**: Tests that may require database, external APIs, or file I/O
- **slow**: Tests that take longer to run (ML model loading, etc.)

Mark tests with:
```python
@pytest.mark.unit
def test_fast_function():
    pass

@pytest.mark.integration
@pytest.mark.slow
def test_slow_integration():
    pass
```

## CI/CD Integration

Tests can be run in CI/CD pipelines using:
```bash
pytest --cov --cov-fail-under=80 --junitxml=results.xml
```

## Debugging Tests

### Run Tests in Debug Mode
```bash
pytest --pdb  # Drop into debugger on failure
```

### VS Code Debugging
Use the "Debug Tests" configuration in `.vscode/launch.json` to debug tests in VS Code.

## Best Practices

1. **Test Isolation**: Each test should be independent
2. **Descriptive Names**: Use clear, descriptive test function names
3. **Arrange-Act-Assert**: Structure tests clearly
4. **Mock External Dependencies**: Use pytest-mock for external services
5. **Test Edge Cases**: Include tests for error conditions and edge cases
6. **Keep Tests Fast**: Avoid slow tests where possible

## Adding New Tests

1. Create test files in appropriate directories
2. Follow naming convention: `test_*.py`
3. Import necessary fixtures from `conftest.py`
4. Add appropriate markers for test categories
5. Update this README if adding new test categories or significant changes