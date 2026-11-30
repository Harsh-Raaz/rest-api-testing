
# REST API Automation Testing Framework

## Overview
Automated REST API testing framework built using Python,
PyTest and Requests.

## Tech Stack
- Python
- PyTest
- Requests
- pytest-html

## Features
- GET, POST, PUT and DELETE API testing
- Positive and negative test scenarios
- HTTP status code validation
- JSON response validation
- Parameterized testing
- Reusable PyTest fixtures
- Centralized configuration
- Automated logging
- HTML test reports

## Installation

```bash
git clone <repository-url>
cd rest-api-testing

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Run Tests

```bash
pytest -v
```

## Generate HTML Report

```bash
mkdir -p reports
pytest -v --html=reports/report.html --self-contained-html
```

## API Used
JSONPlaceholder:
https://jsonplaceholder.typicode.com
