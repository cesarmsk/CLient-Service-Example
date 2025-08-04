# Hunter.io Python Client (API v2)

Supports:

- Email Enrichment (`/people/find`)
- Company Enrichment (`/companies/find`)
- Account Info (`/account`)

## Usage

```python
from app.client import HunterClient

client = HunterClient(api_key="YOUR_API_KEY")
person = client.find_person("user@example.com")
company = client.find_company("example.com")
account = client.account_info()


## Quality Tests (to be run on the root folder)
- pytest
- mypy app/ tests/
- flake8 app/ tests