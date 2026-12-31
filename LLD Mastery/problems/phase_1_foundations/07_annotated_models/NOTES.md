# Problem 07: Annotated Employee, Department, and Address Models

## 1. The Core Problem in Plain English

Employee, department, and address records are easy to represent as dictionaries,
but dictionaries make misspelled fields and invalid values hard to catch.
Typed data models provide a clear shape; `Annotated` adds human-readable field
metadata such as a label and validation rule. Think of it as a form definition
that carries both the data fields and the instructions for checking them.

## 2. Clarifying Questions & Locked Constraints

1. This is a standard-library domain-model exercise, not a database, API
   serializer, ORM, or organization-management service.
2. `Department` has an ID and name; `Address` has street, city, region, and
   postal code; `Employee` has an ID, name, email, department, and address.
3. Models are immutable dataclasses, and employee relationships point to a
   `Department` and `Address` value directly. Departments do not hold a mutable
   back-reference list of employees.
4. `typing.Annotated` metadata documents each field and provides small
   validation rules. Runtime validation is explicit because Python's type
   annotations alone do not enforce values.
5. All fields are required non-empty strings except nested `Department` and
   `Address` objects, which must be the corresponding model types. Email
   validation is intentionally basic (one `@` and non-empty sides), not full
   internet-address verification.

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Use frozen dataclasses for value-oriented model definitions

- **Decision**: Define the three records as `@dataclass(frozen=True)` classes.
- **Alternatives Considered**: Plain dictionaries; mutable classes with
  manually written constructors.
- **Why Rejected**: Dictionaries lack a stable schema and typo protection.
  Manual constructors repeat boilerplate; mutable records make it easier for a
  valid object to become invalid after construction.

### Decision 2: Attach field meaning with `Annotated` metadata

- **Decision**: Use `Annotated[T, FieldRule(...)]` on each model field.
- **Alternatives Considered**: Put all field documentation only in comments;
  create a separate schema dictionary keyed by class and field name.
- **Why Rejected**: Comments cannot be introspected. A separate schema can
  drift from the dataclass definition. `Annotated` keeps metadata next to the
  declared type and is inspectable with `get_type_hints(include_extras=True)`.

### Decision 3: Keep validation small and explicit

- **Decision**: Store callable checks in `FieldRule` metadata and validate
  fields in each model's `__post_init__`, using one shared helper.
- **Alternatives Considered**: Trust annotations; build a general recursive
  validation framework.
- **Why Rejected**: Annotations are not runtime enforcement, while a generic
  framework would be overkill for three simple models. The helper also keeps
  validation consistently attached to construction.

### Decision 4: Model the relationship without a cycle

- **Decision**: Employee contains a department and address; department does not
  contain employee objects.
- **Alternatives Considered**: Bidirectional in-memory relationship; employee
  stores only a department ID.
- **Why Rejected**: Bidirectional mutable lists introduce synchronization and
  equality/serialization cycles. An ID-only link would require a repository
  just to demonstrate the model; the direct typed relationship is clearer here.

## 4. Design Patterns Used

- **Data Transfer Object / domain value model**: dataclasses define structured
  data without service behavior.
- **Metadata-driven validation**: a small shared helper interprets
  `FieldRule` metadata rather than repeating per-field boilerplate.
- **Composition**: `Employee` composes `Department` and `Address` objects.
- No repository, ORM, or factory is needed for the intentionally in-memory
  model-only scope.

## 5. Class & Interaction Blueprint

```text
FieldRule(label, validator)
       ^ attached via Annotated metadata
       |
Department(id, name)       Address(street, city, region, postal_code)
       \                         /
        \                       /
         +---- Employee(id, name, email, department, address)
                            |
                 __post_init__ -> shared validator
                            |
                invalid value -> ValueError
```

## Interview Follow-Up Curveballs

1. **What if addresses or employees are optional or partially known?** Make the
   field's type optional and express requiredness in metadata, then have the
   shared validator distinguish `None` from an invalid non-empty value. Avoid
   overloading empty strings to mean “unknown.”
2. **What if department and employee records are stored in a database?** Replace
   direct object references with stable IDs at the persistence boundary and
   resolve relationships through repositories. Keep these immutable domain
   models independent of a particular ORM.
3. **What if validation rules vary by country or business unit?** Inject a
   validation policy or use composable validators selected by context. Keep
   `Annotated` for stable field semantics, not request-specific policy hidden
   in global mutable state.
