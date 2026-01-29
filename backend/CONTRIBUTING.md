# Contributing to Risk Monitor API

Thank you for considering contributing to Risk Monitor API!

## Development Setup

1. **Fork and clone the repository**
```bash
git clone https://github.com/your-username/risk-monitor-api.git
cd risk-monitor-api
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
make install
# or
pip install -r requirements.txt
```

4. **Set up environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Run development server**
```bash
make dev
# or
uvicorn app.main:app --reload
```

## Code Style

We use the following tools for code quality:

- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

Run formatting:
```bash
make format
```

Run linting:
```bash
make lint
```

## Testing

Write tests for all new features and bug fixes.

**Run tests:**
```bash
make test
# or
pytest
```

**Run specific test:**
```bash
pytest tests/unit/test_security.py
```

**Run with coverage:**
```bash
pytest --cov=app --cov-report=html
```

## Pull Request Process

1. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**
   - Write clean, readable code
   - Follow existing code style
   - Add tests for new features
   - Update documentation

3. **Commit your changes**
```bash
git add .
git commit -m "feat: add new feature"
```

Use conventional commits:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting)
- `refactor:` - Code refactoring
- `test:` - Test changes
- `chore:` - Build/config changes

4. **Push to your fork**
```bash
git push origin feature/your-feature-name
```

5. **Create Pull Request**
   - Go to GitHub and create a PR
   - Describe your changes clearly
   - Reference any related issues

## Code Review

All submissions require review. We'll review your code and may request changes before merging.

## Reporting Bugs

**Before creating a bug report:**
- Check if the bug has already been reported
- Try to reproduce with the latest version

**When creating a bug report, include:**
- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Error messages and logs

## Feature Requests

We welcome feature requests! Please:
- Search existing feature requests first
- Clearly describe the feature and its benefits
- Provide examples if possible

## Documentation

Help improve documentation:
- Fix typos and clarify unclear sections
- Add examples
- Translate to other languages

## Questions?

Feel free to open an issue for any questions!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
