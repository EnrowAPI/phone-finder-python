"""Find mobile phone numbers from LinkedIn profiles or a name and company. Powered by Enrow."""

from typing import Any, Dict, List, Optional

import httpx

__all__ = ["find_phone", "get_phone_result", "find_phones", "get_phone_results"]

BASE_URL = "https://api.enrow.io"


def _request(api_key: str, method: str, path: str, body: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    headers = {"x-api-key": api_key, "Content-Type": "application/json"}
    url = f"{BASE_URL}{path}"

    with httpx.Client() as client:
        response = client.request(method, url, headers=headers, json=body)

    data = response.json()
    if not response.is_success:
        raise Exception(data.get("message", f"API error {response.status_code}"))
    return data


def find_phone(
    api_key: str,
    linkedin_url: Optional[str] = None,
    first_name: Optional[str] = None,
    last_name: Optional[str] = None,
    company_domain: Optional[str] = None,
    company_name: Optional[str] = None,
    custom: Optional[str] = None,
    webhook: Optional[str] = None,
) -> Dict[str, Any]:
    """Start a single phone search. Returns a dict with an 'id' to poll for results."""
    body: Dict[str, Any] = {}
    if linkedin_url:
        body["linkedin_url"] = linkedin_url
    if first_name:
        body["first_name"] = first_name
    if last_name:
        body["last_name"] = last_name
    if company_domain:
        body["company_domain"] = company_domain
    if company_name:
        body["company_name"] = company_name
    if custom:
        body["custom"] = custom
    if webhook:
        body["settings"] = {"webhook": webhook}
    return _request(api_key, "POST", "/phone/single", body)


def get_phone_result(api_key: str, id: str) -> Dict[str, Any]:
    """Retrieve the result of a single phone search by its ID."""
    return _request(api_key, "GET", f"/phone/single?id={id}")


def find_phones(
    api_key: str,
    searches: List[Dict[str, Any]],
    webhook: Optional[str] = None,
) -> Dict[str, Any]:
    """Start a bulk phone search. Returns a dict with a 'batchId' to poll for results."""
    body: Dict[str, Any] = {
        "searches": [
            {
                **( {"linkedin_url": s["linkedin_url"]} if s.get("linkedin_url") else {}),
                **( {"first_name": s["first_name"]} if s.get("first_name") else {}),
                **( {"last_name": s["last_name"]} if s.get("last_name") else {}),
                **( {"company_domain": s["company_domain"]} if s.get("company_domain") else {}),
                **( {"company_name": s["company_name"]} if s.get("company_name") else {}),
                **( {"custom": s["custom"]} if s.get("custom") else {}),
            }
            for s in searches
        ],
    }
    if webhook:
        body["settings"] = {"webhook": webhook}
    return _request(api_key, "POST", "/phone/bulk", body)


def get_phone_results(api_key: str, id: str) -> Dict[str, Any]:
    """Retrieve the results of a bulk phone search by its batch ID."""
    return _request(api_key, "GET", f"/phone/bulk?id={id}")
