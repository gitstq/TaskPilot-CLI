# Contributing to TaskPilot

Thank you for your interest in contributing to TaskPilot! 🎉

## How to Contribute

### Reporting Bugs

- Check if the issue has already been reported
- Include Python version and operating system
- Provide steps to reproduce the bug
- Include error messages and stack traces

### Suggesting Features

- Check if the feature has already been suggested
- Describe the feature and its use case
- Explain why it would be useful

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests if available
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and concise

### Commit Message Format

```
type: subject

body (optional)

footer (optional)
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, semicolons, etc)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Build process or auxiliary tool changes

## Development Setup

```bash
# Clone the repository
git clone https://github.com/gitstq/taskpilot.git
cd taskpilot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .

# Run TaskPilot
taskpilot --help
```

## Questions?

Feel free to open an issue for any questions or discussions.

Thank you for contributing! 🚀
