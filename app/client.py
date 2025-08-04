from typing import Optional
import httpx
from app.models import Person, Company, AccountInfo

API_BASE = "https://api.hunter.io/v2"


class HunterClient:
    def __init__(self, api_key: str) -> None:
        self.api_key = api_key
        self.client = httpx.Client(base_url=API_BASE, timeout=10.0)

    def find_person(
        self,
        email: Optional[str] = None,
        linkedin_handle: Optional[str] = None,
    ) -> Person:
        if not (email or linkedin_handle):
            raise ValueError("Provide either email or LinkedIn handle")

        query_params = {"api_key": self.api_key}

        if email is not None:
            query_params["email"] = email
        elif linkedin_handle is not None:
            query_params["linkedin_handle"] = linkedin_handle

        resp = self.client.get("/people/find", params=query_params)
        resp.raise_for_status()
        return Person.model_validate(resp.json()["data"])

    def find_company(self, domain: str) -> Company:
        query_params = {"api_key": self.api_key, "domain": domain}
        resp = self.client.get("/companies/find", params=query_params)
        resp.raise_for_status()
        return Company.parse_obj(resp.json()["data"])

    def account_info(self) -> AccountInfo:
        resp = self.client.get("/account", params={"api_key": self.api_key})
        resp.raise_for_status()
        return AccountInfo.model_validate(resp.json()["data"])
