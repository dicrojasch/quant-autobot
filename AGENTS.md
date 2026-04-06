# AGENTS.md

This document provides essential instructions for agentic coding agents working in this repository.

## 🛠 Build & Test Commands

### Environment Setup
Ensure you have a Python environment active and dependencies installed:
```bash
pip install -r requirements.txt
```

### Running Tests
The project uses `pytest` for testing.

- **Run all tests:**
  ```bash
  pytest
  ```
- **Run a specific test file:**
  ```bash
  pytest tests/test_strategy.py
  ```
- **Run a specific test function:**
  ```bash
  pytest tests/test_strategy.py::test_strategy_initialization
  ```

### Running the Bot
To run the main application:
```bash
python src/main.py
```
*Note: This requires a valid `config.yaml` and an active IBKR connection.*

## 📝 Code Style Guidelines

### Imports
- Group imports into three sections:
  1. Standard library imports (e.g., `os`, `logging`)
  2. Third-party library imports (e.g., `pandas`, `ib_insymc`, `yaml`)
  3. Local module imports (e.g., `from src.utils import ...`)
- Use absolute imports for local modules (prefer `from src.module import ...` over relative imports).

### Formatting & Types
- Follow PEP 8 standards.
- Use clear, descriptive variable and function names.
- Maintain consistent indentation (4 spaces).
- While this codebase is currently untyped, strive to use type hints for new functions to improve clarity and maintainability.

### Error Handling & Logging
- **Logging:** Always use the `logging` module. Do not use `print()` for application logic.
    - Use `logger = logging.getLogger(__name__)` at the top of each module.
    - Use appropriate levels: `debug` for fine-grained info, `info` for significant events, `error` for failures that require attention.
- **Error Handling:** 
    - Use specific exceptions instead of catching a generic `Exception`.
    - Ensure resources (like connections) are properly cleaned up using `try...finally` or context managers.

### Naming Conventions
- **Classes:** `PascalCase` (e.g., `TradingStrategy`)
- **Functions & Variables:** `snake_case` (e.g., `generate_signal`, `config_path`)
- **Constants:** `UPPER_SNAKE_CASE` (e.g., `DEFAULT_LOG_LEVEL`)
- **Modules/Files:** `snake_case`

## 📂 Project Structure
- `src/`: Core application logic.
- `tests/`: Test suite.
- `data/`: Local data storage.
- `logs/`: Application log files.
- `config.yaml`: Configuration parameters.
