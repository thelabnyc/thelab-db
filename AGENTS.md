# AGENTS.md

## Project Overview

**thelabdb** is a Django package providing custom database fields and utilities: Fernet-based encrypted fields, character field variants, Pydantic-backed JSON fields, PostgreSQL view ORM integration, and transaction middleware.

Documentation: [https://thelabnyc.gitlab.io/thelab-db](https://thelabnyc.gitlab.io/thelab-db)

## Common Commands

### Testing

```bash
# Run full test suite via tox (see tox.ini)
uv run tox

# Run tests with SQLite (universal tests only)
DJANGO_SETTINGS_MODULE=thelabdb.tests.settings.sqlite uv run coverage run manage.py test --noinput -v 2 thelabdb.tests.testsuniv

# Run tests with PostgreSQL (includes PG-specific tests)
DJANGO_SETTINGS_MODULE=thelabdb.tests.settings.pg uv run coverage run manage.py test --noinput -v 2 thelabdb.tests.testsuniv thelabdb.tests.testspg

# Run a single test file
DJANGO_SETTINGS_MODULE=thelabdb.tests.settings.sqlite uv run python manage.py test thelabdb.tests.testsuniv.test_middleware

# Run a single test class or method
DJANGO_SETTINGS_MODULE=thelabdb.tests.settings.sqlite uv run python manage.py test thelabdb.tests.testsuniv.test_middleware.AtomicMutatingRequestsMiddlewareTests.test_get_does_not_use_transaction
```

### Type Checking & Linting

```bash
uv run mypy thelabdb/
prek run --all-files
```

### Documentation

```bash
make docs_serve   # Serve docs locally with live reload
make docs_build   # Build docs
```

## Architecture

### Module Structure

- **`thelabdb.fields`** - Custom Django model fields
  - `fernet.py`: Fernet-encrypted field variants (`EncryptedTextField`, `EncryptedCharField`, `EncryptedIntegerField`, etc.)
  - `char.py`: `UppercaseCharField`, `NullCharField` (stores empty strings as `NULL`)
  - `pydantic.py`: `PydanticField` for JSON fields backed by Pydantic models
  - `hkdf.py`: HKDF key derivation for encrypted fields
- **`thelabdb.middleware`** - `AtomicMutatingRequestsMiddleware`
  - Wraps `POST`/`PUT`/`PATCH`/`DELETE` in `transaction.atomic()`, bypasses `GET`/`HEAD`/`OPTIONS`/`TRACE`
  - Provides `set_rollback()` for DRF exception handlers
- **`thelabdb.pgviews`** - PostgreSQL view ORM integration
  - `View`, `ReadOnlyView`, `MaterializedView`, `ReadOnlyMaterializedView` base classes
  - Management commands: `sync_pgviews`, `clear_pgviews`

### Test Organization

- `thelabdb/tests/testsuniv/` - Tests that run on both SQLite and PostgreSQL
- `thelabdb/tests/testspg/` - PostgreSQL-specific tests (pgviews)
- `thelabdb/tests/settings/` - Django settings for different test environments

## Code Quality Requirements

- Strict mypy type checking (see `pyproject.toml`)
- Python 3.14+ syntax
- Conventional commit messages validated via `prek`
