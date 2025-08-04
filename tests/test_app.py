from typing import Callable

from httpx import BaseTransport, Request, Response

from app.client import HunterClient
from app.models import AccountInfo, Company, Person


class DummyTransport(BaseTransport):
    def __init__(self, mock_handler: Callable[[Request], Response]) -> None:
        self.mock_handler = mock_handler

    def __call__(self, request: Request) -> Response:
        return self.mock_handler(request)

    def handle_request(self, request: Request) -> Response:
        return self.mock_handler(request)


def person_mock_handler(_: Request) -> Response:
    return Response(
        status_code=200,
        json={
            "data": {
                "id": "id1",
                "email": "foo@bar.com",
                "fullName": "Foo Bar",
            },
        },
    )


def company_mock_handler(_: Request) -> Response:
    return Response(
        status_code=200,
        json={
            "data": {
                "id": "c1",
                "domain": "bar.com",
                "name": "Bar Inc",
            },
        },
    )


def account_mock_handler(_: Request) -> Response:
    return Response(
        status_code=200,
        json={
            "data": {
                "plan": "Free",
                "calls": 1000,
                "credits": 50,
                "month": "2025-08",
            },
        },
    )


class TestHunterClient:
    def setup_method(self) -> None:
        self.client = HunterClient(api_key="test")

    def test_find_person(self) -> None:
        self._set_transport(person_mock_handler)
        person = self.client.find_person("foo@bar.com")
        assert isinstance(person, Person)
        assert person.email == "foo@bar.com"

    def test_find_company(self) -> None:
        self._set_transport(company_mock_handler)
        company = self.client.find_company("bar.com")
        assert isinstance(company, Company)
        assert company.domain == "bar.com"

    def test_account_info(self) -> None:
        self._set_transport(account_mock_handler)
        account_info = self.client.account_info()
        assert isinstance(account_info, AccountInfo)

    def _set_transport(self, mock_handler: Callable[[Request], Response]) -> None:
        self.client.client = self.client.client.__class__(
            base_url=self.client.client.base_url,
            timeout=self.client.client.timeout,
            transport=DummyTransport(mock_handler),
        )
