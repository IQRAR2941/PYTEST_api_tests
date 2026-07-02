# pytest — Fixtures & conftest Practice

Test suite demonstrating pytest fixtures and shared test configuration using conftest.py.

## What's covered

- pytest fixtures with @pytest.fixture
- yield for setup and automatic cleanup
- conftest.py — sharing fixtures across multiple test files
- Session-based API testing with shared headers
- Assertions on status codes, response fields, and data types

## Project Structure

- conftest.py — shared fixtures (url, session)
- test_users.py — user endpoint tests
- test_posts.py — post endpoint tests
- test_fixtures.py — fixtures practice
- .gitignore — excluded files

## How to run

1. Create and activate virtual environment
2. Install dependencies: pip install pytest requests
3. Run tests: pytest -v

## Tools

- Python
- pytest
- requests
- Git and GitHub

## Author

Iqrar | Aspiring QA Automation Engineer
GitHub: https://github.com/IQRAR2941