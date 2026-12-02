"""What the model extracts from one job posting.

Every fact is either stated, with a quote from the posting that supports it, or unknown.
Eligibility is not decided here: rules in djr-api compare these facts to the profile.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

SCHEMA_VERSION = "1"

Quote = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class Fact[T](BaseModel):
    """One extracted value with the quote that supports it, or unknown (both None)."""

    model_config = ConfigDict(frozen=True)

    value: T | None = None
    quote: str | None = None

    @model_validator(mode="after")
    def _quote_matches_value(self) -> Self:
        has_quote = self.quote is not None and self.quote.strip() != ""
        if self.value is not None and not has_quote:
            raise ValueError("a stated value needs a quote from the posting")
        if self.value is None and self.quote is not None:
            raise ValueError("an unknown value cannot carry a quote")
        return self

    @classmethod
    def unknown(cls) -> Self:
        return cls()

    @property
    def is_unknown(self) -> bool:
        return self.value is None


class WorkMode(StrEnum):
    remote = "remote"
    hybrid = "hybrid"
    onsite = "onsite"


class ContractType(StrEnum):
    b2b = "b2b"
    employment = "employment"
    freelance = "freelance"
    internship = "internship"


class Seniority(StrEnum):
    intern = "intern"
    junior = "junior"
    mid = "mid"
    senior = "senior"
    lead = "lead"
    staff = "staff"
    principal = "principal"


class Salary(BaseModel):
    model_config = ConfigDict(frozen=True)

    min: float | None = Field(default=None, ge=0)
    max: float | None = Field(default=None, ge=0)
    currency: Annotated[str, StringConstraints(to_upper=True, min_length=3, max_length=3)]
    period: Literal["hour", "day", "month", "year"]
    basis: Literal["gross", "net", "plus_vat", "unknown"] = "unknown"

    @model_validator(mode="after")
    def _range_is_ordered(self) -> Self:
        if self.min is None and self.max is None:
            raise ValueError("salary needs a min or a max")
        if self.min is not None and self.max is not None and self.min > self.max:
            raise ValueError("salary min is above max")
        return self


class Skill(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    quote: Quote


class LanguageRequirement(BaseModel):
    """A spoken language. `level` is kept as written (e.g. "B2", "fluent")."""

    model_config = ConfigDict(frozen=True)

    language: Annotated[str, StringConstraints(to_lower=True, min_length=2, max_length=3)]
    level: str | None = None
    quote: Quote


class JobExtraction(BaseModel):
    model_config = ConfigDict(frozen=True)

    schema_version: Literal["1"] = SCHEMA_VERSION

    seniority: Fact[Seniority] = Fact[Seniority]()
    min_years_experience: Fact[int] = Fact[int]()

    work_mode: Fact[WorkMode] = Fact[WorkMode]()
    office_locations: Fact[list[str]] = Fact[list[str]]()
    remote_countries: Fact[list[str]] = Field(
        default=Fact[list[str]](),
        description="Where a remote worker may live: ISO 3166 alpha-2 codes, or 'EU'/'EEA'.",
    )
    time_zone: Fact[str] = Fact[str]()
    relocation_required: Fact[bool] = Fact[bool]()
    work_authorization_required: Fact[bool] = Fact[bool]()

    contract_types: Fact[list[ContractType]] = Fact[list[ContractType]]()
    paid: Fact[bool] = Fact[bool]()
    salary: Fact[Salary] = Fact[Salary]()

    required_languages: list[LanguageRequirement] = []
    required_skills: list[Skill] = []
    nice_to_have_skills: list[Skill] = []

    industry: Fact[str] = Fact[str]()
    start_date: Fact[str] = Fact[str]()

    def quotes(self) -> list[tuple[str, str]]:
        """Every quote with the field it supports, in field order."""
        found: list[tuple[str, str]] = []
        for name in type(self).model_fields:
            item = getattr(self, name)
            if isinstance(item, Fact) and item.quote is not None:
                found.append((name, item.quote))
            elif isinstance(item, list):
                found.extend((f"{name}[{i}]", entry.quote) for i, entry in enumerate(item))
        return found
