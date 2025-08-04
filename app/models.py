from typing import Optional
from pydantic import BaseModel


class Geo(BaseModel):
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    lat: Optional[float] = None
    lng: Optional[float] = None


class Employment(BaseModel):
    domain: Optional[str] = None
    name: Optional[str] = None
    title: Optional[str] = None
    role: Optional[str] = None
    seniority: Optional[str] = None


class Person(BaseModel):
    id: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    given_name: Optional[str] = None
    family_name: Optional[str] = None
    location: Optional[str] = None
    time_zone: Optional[str] = None
    utc_offset: Optional[int] = None
    geo: Optional[Geo] = None
    bio: Optional[str] = None
    employment: Optional[Employment] = None


class Company(BaseModel):
    id: str
    name: Optional[str] = None
    domain: str
    description: Optional[str] = None
    founded_year: Optional[int] = None
    location: Optional[str] = None
    time_zone: Optional[str] = None
    utc_offset: Optional[int] = None
    geo: Optional[Geo] = None


class AccountInfo(BaseModel):
    plan: Optional[str] = None
    calls: Optional[int] = None
    credits: Optional[int] = None
    month: Optional[str] = None
