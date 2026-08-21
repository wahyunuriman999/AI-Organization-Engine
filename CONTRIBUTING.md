# Contributing to AI Organization Engine

First off, thank you for considering contributing to the AI Organization Engine! We welcome contributions from anyone and are grateful for even the smallest of fixes.

## Development Setup

1. Fork the repository and clone your fork.
2. Install dependencies: `pip install -r requirements.txt` (and `pip install pytest pytest-asyncio httpx` for testing).
3. Ensure you have SQLite for local database persistence.
4. (Optional) Provide your LLM Keys in the `.env` file for real AI inference. Without keys, the `MockProvider` will safely simulate all AI interactions.

## Pull Request Process

1. Create a new branch for your feature (`feature/amazing-new-engine`) or bug fix (`fix/approval-bug`).
2. Implement your changes.
3. **Write Tests:** Ensure you add tests covering your changes in the `tests/unit/` folder.
4. **Run Tests:** Run the full test suite locally using `pytest tests/ -v`. Your PR will not be merged if tests fail (we require 100% pass rate).
5. Open a Pull Request with a clear title and description against the `main` branch.
6. A maintainer will review your code. 

## Code of Conduct
By participating in this project, you agree to abide by our standard community guidelines. Be respectful, constructive, and focus on the technical merits of the project.
