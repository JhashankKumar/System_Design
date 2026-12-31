import unittest
from typing import Annotated, get_type_hints

from solution import Address, Department, Employee, FieldRule


class TestAnnotatedModels(unittest.TestCase):
    def setUp(self) -> None:
        self.department = Department("D-7", "Research")
        self.address = Address("12 Oak Road", "Denver", "CO", "80202")

    def test_employee_composes_immutable_typed_models(self) -> None:
        employee = Employee(
            "E-5", "Jordan Lee", "jordan@example.com", self.department, self.address
        )
        self.assertIs(employee.department, self.department)
        self.assertIs(employee.address, self.address)
        with self.assertRaises((AttributeError, TypeError)):
            employee.name = "Changed"  # type: ignore[misc]

    def test_annotated_metadata_is_introspectable(self) -> None:
        hints = get_type_hints(Employee, include_extras=True)
        self.assertIs(get_type_hints(Employee, include_extras=True)["email"].__origin__, str)
        email_metadata = hints["email"].__metadata__
        rule = next(item for item in email_metadata if isinstance(item, FieldRule))
        self.assertEqual(rule.label, "Email")
        self.assertIs(get_type_hints(Employee, include_extras=True)["department"].__origin__, Department)

    def test_text_and_email_validation(self) -> None:
        with self.assertRaisesRegex(ValueError, "Department name"):
            Department("D-8", "  ")
        with self.assertRaisesRegex(ValueError, "Postal code"):
            Address("1 Main", "Denver", "CO", "")
        for email in ("", "no-at-symbol", "@domain.com", "person@"):
            with self.subTest(email=email), self.assertRaisesRegex(ValueError, "Email"):
                Employee("E-1", "Sam", email, self.department, self.address)

    def test_nested_models_are_type_checked(self) -> None:
        with self.assertRaisesRegex(ValueError, "Department must be a Department"):
            Employee("E-1", "Sam", "sam@example.com", "D-7", self.address)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Address must be an Address"):
            Employee("E-1", "Sam", "sam@example.com", self.department, None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
