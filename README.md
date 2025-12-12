# Python Development Project

A Python 3.x development project with modern tooling and best practices.

## Features

- Python 3.8+ support
- Automated testing with pytest
- Code formatting with Black
- Linting with Ruff
- Type checking with mypy
- Pre-configured development environment

## Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
make install-dev
# Or manually:
pip install -r requirements-dev.txt
```

## Development

### Running Tests

Run the test suite with coverage:
```bash
make test
# Or manually:
pytest
```

### Code Formatting

Format code with Black:
```bash
make format
# Or manually:
black .
```

### Linting

Run linting checks:
```bash
make lint
# Or manually:
ruff check .
mypy src
```

### Available Make Commands

- `make help` - Show all available commands
- `make install` - Install production dependencies
- `make install-dev` - Install development dependencies
- `make test` - Run tests with coverage
- `make lint` - Run linting checks
- `make format` - Format code with black
- `make clean` - Remove build artifacts and cache files

## Project Structure

```
.
├── src/              # Source code
│   ├── __init__.py
│   └── example.py    # Example module
├── tests/            # Test files
│   ├── __init__.py
│   └── test_example.py
├── pyproject.toml    # Project configuration
├── requirements.txt  # Production dependencies
├── requirements-dev.txt  # Development dependencies
├── Makefile          # Development tasks
└── README.md         # This file
```

## Development Guidelines

- **Default Language**: Python 3.x
- All implementations should be in Python unless explicitly stated otherwise
- Follow PEP 8 style guidelines (enforced by Black and Ruff)
- Write tests for all new functionality
- Maintain type hints for better code quality
- Keep code coverage above 80%

## Contributing

1. Create a new branch for your feature
2. Write tests for your changes
3. Ensure all tests pass and linting checks succeed
4. Submit a pull request
