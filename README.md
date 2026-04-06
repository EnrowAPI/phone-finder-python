# Phone Finder - Python Library

[![PyPI version](https://img.shields.io/pypi/v/phone-finder.svg)](https://pypi.org/project/phone-finder/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/EnrowAPI/phone-finder-python)](https://github.com/EnrowAPI/phone-finder-python)
[![Last commit](https://img.shields.io/github/last-commit/EnrowAPI/phone-finder-python)](https://github.com/EnrowAPI/phone-finder-python/commits)

Find mobile phone numbers from LinkedIn profiles or a name and company. Integrate phone discovery into your sales outreach or enrichment pipeline.

Powered by [Enrow](https://enrow.io) -- only charged when a phone number is found.

## Installation

```bash
pip install phone-finder
```

Requires Python 3.8+. Only dependency: `httpx`.

## Simple Usage

### Search by LinkedIn URL (preferred)

```python
from enrow_phone_finder import find_phone, get_phone_result

search = find_phone(
    api_key="your_api_key",
    linkedin_url="https://www.linkedin.com/in/timcook/",
)

result = get_phone_result("your_api_key", search["id"])

print(result["number"])        # +14155551234
print(result["country"])       # US
print(result["qualification"]) # found
```

### Search by name and company

```python
search = find_phone(
    api_key="your_api_key",
    full_name="Tim Cook",
    company_domain="apple.com",
)
```

`find_phone` returns a search ID. The search runs asynchronously -- call `get_phone_result` to retrieve the result once it's ready. You can also pass a `webhook` URL to get notified automatically.

## Search by company name

If you don't have the domain, you can search by company name instead.

```python
search = find_phone(
    api_key="your_api_key",
    full_name="Tim Cook",
    company_name="Apple Inc.",
)
```

## Bulk search

```python
from enrow_phone_finder import find_phones, get_phone_results

batch = find_phones(
    api_key="your_api_key",
    searches=[
        {"linkedin_url": "https://www.linkedin.com/in/timcook/"},
        {"full_name": "Satya Nadella", "company_domain": "microsoft.com"},
        {"full_name": "Jensen Huang", "company_name": "NVIDIA"},
    ],
)

# batch["batchId"], batch["total"], batch["status"]

results = get_phone_results("your_api_key", batch["batchId"])
# results["results"] -- list of phone result dicts
```

Up to 5,000 searches per batch. Pass a `webhook` URL to get notified when the batch completes.

## Error handling

```python
try:
    find_phone(api_key="bad_key", linkedin_url="https://www.linkedin.com/in/test/")
except Exception as e:
    # str(e) contains the API error description
    # Common errors:
    # - "Invalid or missing API key" (401)
    # - "Your credit balance is insufficient." (402)
    # - "Rate limit exceeded" (429)
    print(e)
```

## Getting an API key

Register at [app.enrow.io](https://app.enrow.io) to get your API key. You get **50 free credits** with no credit card required.

50 credits per phone found (only charged when found). Paid plans start at **$17/mo** for 20 phones up to **$497/mo** for 2,000 phones. See [pricing](https://enrow.io/pricing).

## Documentation

- [Enrow API documentation](https://docs.enrow.io)
- [Full Enrow SDK](https://github.com/EnrowAPI/enrow-python) -- includes email finder, email verifier, reverse email lookup, and more

## License

MIT -- see [LICENSE](LICENSE) for details.
