# Mini Project 4: Retry Wrapper for a Flaky API

## Overview

A Python retry wrapper that handles temporary failures using exponential backoff.

The project demonstrates how backend applications can handle unreliable API requests without unnecessarily retrying permanent errors.

## Features

- Automatic retries for transient errors.
- Exponential backoff.
- Immediate failure for permanent errors.
- Logging of failed attempts and retry delays.
- Dependency injection for testable sleep behaviour.
- Unit testing with pytest.

## Technologies

- Python 3.14
- pytest
- Python logging
- Type hints

## Project Structure

```text
retry-wrapper/
├── src/
│   └── retry_wrapper/
│       ├── __init__.py
│       └── retry.py
├── tests/
│   └── test_retry.py
├── README.md
├── requirements.txt
├── pyproject.toml
└── .gitignore
```

## Installation

```bash
python -m venv .venv
```

Activate the virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Run Tests

```bash
python -m pytest -v
```

## Key Concepts Learned

- Exception handling
- Custom exceptions
- Callable and TypeVar
- Exponential backoff
- Logging
- Dependency injection
- Unit testing with pytest

## Test Results

All five unit tests passed, verifying retry recovery, maximum attempts, permanent error handling, unexpected error handling, and logging behaviour.

## Repository

GitHub: https://github.com/poojita4114/retry-wrapper