from __future__ import annotations

from dataclasses import dataclass, fields
from typing import Annotated, Callable, get_args, get_origin, get_type_hints


@dataclass(frozen=True)
class FieldRule:
    label: str
    validator: Callable[[object], bool] | None = None
    required: bool = True


def _non_empty_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _simple_email(value: object) -> bool:
    if not isinstance(value, str) or value.count("@") != 1:
        return False
    local, domain = value.split("@")
    return bool(local.strip()) and bool(domain.strip())


def _validate_annotated_fields(instance: object) -> None:
    hints = get_type_hints(type(instance), include_extras=True)
    for field in fields(instance):
        annotation = hints[field.name]
        metadata: tuple[object, ...] = ()
        if get_origin(annotation) is Annotated:
            annotation, *metadata = get_args(annotation)
        value = getattr(instance, field.name)
        rule = next((item for item in metadata if isinstance(item, FieldRule)), None)
        if rule is None:
            continue
        if value is None:
            if rule.required:
                if isinstance(annotation, type) and annotation in (Department, Address):
                    raise ValueError(f"{rule.label} must be an {annotation.__name__}.")
                raise ValueError(f"{rule.label} is required.")
            continue
        if isinstance(annotation, type) and not isinstance(value, annotation):
            raise ValueError(f"{rule.label} must be a {annotation.__name__}.")
        if rule.validator is not None and not rule.validator(value):
            raise ValueError(f"{rule.label} is invalid.")


@dataclass(frozen=True)
class Department:
    department_id: Annotated[
        str, FieldRule("Department ID", validator=_non_empty_text)
    ]
    name: Annotated[str, FieldRule("Department name", validator=_non_empty_text)]

    def __post_init__(self) -> None:
        _validate_annotated_fields(self)


@dataclass(frozen=True)
class Address:
    street: Annotated[str, FieldRule("Street", validator=_non_empty_text)]
    city: Annotated[str, FieldRule("City", validator=_non_empty_text)]
    region: Annotated[str, FieldRule("Region", validator=_non_empty_text)]
    postal_code: Annotated[str, FieldRule("Postal code", validator=_non_empty_text)]

    def __post_init__(self) -> None:
        _validate_annotated_fields(self)


@dataclass(frozen=True)
class Employee:
    employee_id: Annotated[
        str, FieldRule("Employee ID", validator=_non_empty_text)
    ]
    name: Annotated[str, FieldRule("Employee name", validator=_non_empty_text)]
    email: Annotated[str, FieldRule("Email", validator=_simple_email)]
    department: Annotated[Department, FieldRule("Department")]
    address: Annotated[Address, FieldRule("Address")]

    def __post_init__(self) -> None:
        _validate_annotated_fields(self)


if __name__ == "__main__":
    engineering = Department("D-10", "Engineering")
    office = Address("1 Market Street", "San Francisco", "CA", "94105")
    employee = Employee("E-42", "Avery Chen", "avery@example.com", engineering, office)
    print(f"{employee.name} works in {employee.department.name} at {employee.address.city}.")
