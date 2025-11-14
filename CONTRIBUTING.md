# Contributing to TaskFlow Pro

First off, thank you for considering contributing to TaskFlow Pro! It's people like you that make TaskFlow Pro such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by a Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to halimabenchaa@example.com.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title** for the issue to identify the problem.
* **Describe the exact steps which reproduce the problem** in as many details as possible.
* **Provide specific examples to demonstrate the steps**.
* **Describe the behavior you observed after following the steps** and point out what exactly is the problem with that behavior.
* **Explain which behavior you expected to see instead and why.**
* **Include screenshots and animated GIFs** if possible.

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title** for the issue to identify the suggestion.
* **Provide a step-by-step description of the suggested enhancement** in as many details as possible.
* **Provide specific examples to demonstrate the steps** or point out the part of TaskFlow Pro where the suggestion is related to.
* **Describe the current behavior** and **explain which behavior you expected to see instead** and why.
* **Explain why this enhancement would be useful** to most TaskFlow Pro users.

### Pull Requests

* Fill in the required template
* Do not include issue numbers in the PR title
* Follow the Python and TypeScript styleguides
* Include thoughtfully-worded, well-structured tests
* Document new code
* End all files with a newline

## Development Process

### Backend Development

1. **Fork and Clone**
```bash
git clone https://github.com/your-username/taskflow-pro.git
cd taskflow-pro
```

2. **Set Up Backend Environment**
```bash
cd backend
uv sync
source .venv/bin/activate
```

3. **Run Tests**
```bash
pytest
```

4. **Code Style**
   - We use `ruff` for linting
   - Run `ruff check .` before committing
   - Run `ruff format .` to auto-format code

### Frontend Development

1. **Set Up Frontend Environment**
```bash
cd frontend
yarn install
```

2. **Run Development Server**
```bash
yarn dev
```

3. **Run Tests**
```bash
npx playwright test
```

4. **Code Style**
   - We use Biome for linting
   - Run `yarn lint` before committing

### Database Migrations

When you make changes to database models:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head
```

### Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line

Example:
```
Add category filtering to items API

- Implement category filter parameter
- Add tests for category filtering
- Update API documentation

Closes #123
```

### Branch Naming

* `feature/` - New features
* `fix/` - Bug fixes
* `docs/` - Documentation changes
* `refactor/` - Code refactoring
* `test/` - Adding tests
* `chore/` - Maintenance tasks

Examples:
* `feature/add-export-functionality`
* `fix/login-validation-error`
* `docs/update-api-documentation`

## Project Structure

```
taskflow-pro/
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── core/         # Core functionality
│   │   ├── models.py     # Database models
│   │   ├── crud.py       # CRUD operations
│   │   └── main.py       # FastAPI app
│   └── tests/            # Backend tests
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── routes/       # Pages
│   │   ├── hooks/        # Custom hooks
│   │   └── client/       # API client
│   └── tests/            # E2E tests
└── docker-compose.yml
```

## Styleguides

### Python Styleguide

* Follow PEP 8
* Use type hints
* Maximum line length: 88 characters (Black default)
* Use docstrings for all public modules, functions, classes, and methods

Example:
```python
def get_user_by_email(
    session: Session,
    email: str
) -> User | None:
    """
    Retrieve a user by their email address.

    Args:
        session: Database session
        email: User's email address

    Returns:
        User object if found, None otherwise
    """
    return session.exec(
        select(User).where(User.email == email)
    ).first()
```

### TypeScript Styleguide

* Use functional components with hooks
* Use TypeScript strict mode
* Prefer `const` over `let`
* Use meaningful variable names

Example:
```typescript
interface UserProfile {
  email: string
  fullName: string
  isActive: boolean
}

export const UserCard: React.FC<{ user: UserProfile }> = ({ user }) => {
  const { email, fullName, isActive } = user

  return (
    <Card>
      <Heading size="md">{fullName}</Heading>
      <Text>{email}</Text>
      <Badge colorScheme={isActive ? "green" : "red"}>
        {isActive ? "Active" : "Inactive"}
      </Badge>
    </Card>
  )
}
```

## Testing Guidelines

### Backend Tests

* Write tests for all new features
* Aim for at least 80% code coverage
* Use pytest fixtures
* Test both success and error cases

```python
def test_create_item(client: TestClient, superuser_token_headers: dict[str, str]) -> None:
    data = {"title": "Test Item", "description": "Test Description"}
    response = client.post(
        f"{settings.API_V1_STR}/items/",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == data["title"]
    assert "id" in content
```

### Frontend Tests

* Write E2E tests for critical user flows
* Test accessibility
* Test responsive design

## Documentation

* Update README.md if you change functionality
* Update API documentation if you change endpoints
* Add comments for complex logic
* Update deployment.md for deployment-related changes

## Questions?

Feel free to open an issue with your question or contact me directly.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to TaskFlow Pro!

**Halima Benchaa**
