import pytest
from pydantic import ValidationError

from djr_contracts.extraction import (
    ContractType,
    Fact,
    JobExtraction,
    LanguageRequirement,
    Salary,
    Skill,
    WorkMode,
)


def test_unknown_fact_has_no_value_and_no_quote():
    fact = Fact[WorkMode].unknown()
    assert fact.is_unknown
    assert fact.value is None
    assert fact.quote is None


def test_stated_fact_needs_a_quote():
    with pytest.raises(ValidationError, match="quote"):
        Fact[WorkMode](value=WorkMode.remote, quote=None)


def test_unknown_fact_cannot_carry_a_quote():
    with pytest.raises(ValidationError, match="quote"):
        Fact[WorkMode](value=None, quote="100% remote")


def test_blank_quote_counts_as_missing():
    with pytest.raises(ValidationError, match="quote"):
        Fact[WorkMode](value=WorkMode.remote, quote="   ")


def test_empty_extraction_is_all_unknown():
    extraction = JobExtraction()
    assert extraction.work_mode.is_unknown
    assert extraction.salary.is_unknown
    assert extraction.remote_countries.is_unknown
    assert extraction.required_skills == []


def test_skill_needs_a_quote():
    with pytest.raises(ValidationError):
        Skill(name="Swift", quote="")


def test_salary_range_must_be_ordered():
    with pytest.raises(ValidationError, match="min"):
        Salary(min=160, max=140, currency="PLN", period="hour")


def test_extraction_round_trips_through_json():
    extraction = JobExtraction(
        work_mode=Fact[WorkMode](value=WorkMode.remote, quote="100% remote"),
        contract_types=Fact[list[ContractType]](
            value=[ContractType.b2b], quote="Contract type: B2B"
        ),
        salary=Fact[Salary](
            value=Salary(min=110, max=150, currency="PLN", period="hour"),
            quote="Rate: 110 - 150 PLN + VAT / h",
        ),
        required_languages=[
            LanguageRequirement(language="en", level="good", quote="good command of English")
        ],
        required_skills=[Skill(name="Swift", quote="strong practical experience with Swift")],
    )
    again = JobExtraction.model_validate_json(extraction.model_dump_json())
    assert again == extraction


def test_quotes_lists_every_quote_with_its_field():
    extraction = JobExtraction(
        work_mode=Fact[WorkMode](value=WorkMode.remote, quote="100% remote"),
        required_skills=[Skill(name="Swift", quote="Swift")],
    )
    assert extraction.quotes() == [
        ("work_mode", "100% remote"),
        ("required_skills[0]", "Swift"),
    ]


def test_json_schema_is_available_for_prompts():
    schema = JobExtraction.model_json_schema()
    assert "work_mode" in schema["properties"]
