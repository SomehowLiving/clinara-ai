# Contributing to ClinaraAI

ClinaraAI accepts improvements that make the platform safer, clearer, easier to run, or more useful for clinical decision support research.

## Conduct

- Be respectful and constructive.
- Keep patient safety and medical ethics central to design decisions.
- Prefer explainable, reviewable behavior over opaque automation.
- Document assumptions when touching model behavior or clinical workflows.

## Issues

For bugs, include:

- A clear description of the problem.
- Steps to reproduce it.
- Expected and actual behavior.
- OS, Python version, Node version, and relevant logs.

For enhancements, describe:

- The user or workflow it helps.
- Why the change belongs in ClinaraAI.
- Any safety, privacy, or validation concerns.

## Pull Requests

1. Fork the repository.
2. Create a focused branch.
3. Make the change with tests where practical.
4. Run the relevant checks.
5. Update documentation when behavior changes.
6. Open a pull request with a direct summary and verification notes.

```bash
git clone https://github.com/YOUR_USERNAME/clinara-ai.git
cd clinara-ai
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest
```

## Coding Standards

- Python should follow PEP 8 and use type hints where they clarify contracts.
- React code should use functional components and the existing ESLint setup.
- Components should remain small enough to test and reason about.
- Documentation should be concise, accurate, and updated alongside user-facing changes.

## Medical AI Safety

Do not add autonomous diagnosis, prescription, or dosage behavior. ClinaraAI should support clinical review, not replace it. High-risk predictions must remain explainable and clearly framed as advisory.

## Commit Messages

Use conventional commit-style messages:

```text
feat(agents): add kidney disease prediction workflow

- Adds model adapter and validation tests
- Documents expected inputs and limitations
- Updates dashboard copy for the new node
```

Useful types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, and `chore`.
