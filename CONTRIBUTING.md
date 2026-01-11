# Contributing to kerchunk-geoh5

Thank you for your interest in contributing to kerchunk-geoh5! This document provides guidelines for contributing to the project.

## Development Setup

### Prerequisites
- Python 3.8 or higher
- Git
- pip

### Setting up development environment

1. Clone the repository:
```bash
git clone https://github.com/RichardScottOZ/Kerchunk-geoh5.git
cd Kerchunk-geoh5
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install in development mode with all dependencies:
```bash
pip install -e ".[all,dev]"
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write descriptive docstrings for all public functions and classes
- Keep functions focused and modular

### Running linters

```bash
# Format code with black
black kerchunk_geoh5/

# Check style with flake8
flake8 kerchunk_geoh5/

# Type checking with mypy
mypy kerchunk_geoh5/
```

## Testing

### Running tests

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=kerchunk_geoh5 tests/

# Run specific test file
python -m pytest tests/test_reader.py
```

### Writing tests

- Write unit tests for new functionality
- Ensure tests are independent and can run in any order
- Use descriptive test names
- Mock external dependencies (S3, file systems, etc.)

## Pull Request Process

1. Fork the repository
2. Create a new branch for your feature/fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make your changes:
   - Write code
   - Add tests
   - Update documentation

4. Ensure all tests pass:
   ```bash
   python -m pytest tests/
   ```

5. Commit your changes:
   ```bash
   git add .
   git commit -m "Description of your changes"
   ```

6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

7. Open a Pull Request

## Documentation

- Update README.md if adding new features
- Add docstrings to new functions/classes
- Update examples if the API changes
- Add examples for new functionality

## Areas for Contribution

### High Priority
- Additional test coverage
- Integration tests with real geoh5 files
- Performance optimizations
- Error handling improvements

### Medium Priority
- Support for additional cloud storage providers (Azure, GCS)
- CLI interface for common operations
- Visualization utilities
- Data validation tools

### Low Priority
- Additional file format support
- Advanced caching strategies
- Parallel processing improvements

## Questions?

If you have questions about contributing, please:
1. Check existing issues and pull requests
2. Open a new issue with your question
3. Reach out to maintainers

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Prioritize the community's well-being

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
