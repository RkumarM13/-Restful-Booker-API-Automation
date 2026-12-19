# Restful-Booker API Automation (Python + Pytest)

![API Tests](https://github.com)

Automated REST API test suite built with **Python**, **Requests**, and **Pytest** targeting the Restful-Booker hotel booking API.

## Test Coverage
- **Authentication (`POST /auth`):** Valid token generation and invalid credential rejection
- **Create & Read (`POST /booking`, `GET /booking/{id}`):** End-to-end payload validation and status code checks
- **Update & Delete (`PUT /booking/{id}`, `DELETE /booking/{id}`):** Cookie-based token authorization, field updates, and `404` deletion verification

## How to Run Locally
```bash
pip install -r requirements.txt
python -m pytest -v -s
```
