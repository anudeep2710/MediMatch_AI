# Contributing to MediMatch AI

First off, thank you for considering contributing to MediMatch AI! It's people like you that make this project such a great tool for the drug discovery community.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps to reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots if possible**
* **Include your environment details** (OS, Python version, browser, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and explain the behavior you expected to see**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Do not include issue numbers in the PR title
* Follow the Python style guide (PEP 8)
* Include thoughtful comments in your code
* End all files with a newline
* Update the README.md with details of changes if applicable

## Development Process

1. **Fork the repo** and create your branch from `main`
2. **Make your changes** and test thoroughly
3. **Ensure the code follows** PEP 8 style guidelines
4. **Update documentation** if you've changed APIs or added features
5. **Write clear commit messages** following conventional commits
6. **Submit a pull request**

### Setting Up Development Environment

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/MediMatch_AI.git
cd MediMatch_AI

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Coding Standards

* Follow PEP 8 style guide
* Use meaningful variable and function names
* Add docstrings to functions and classes
* Keep functions small and focused
* Write comments for complex logic
* Use type hints where appropriate

### Commit Message Guidelines

We follow the Conventional Commits specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types:
* **feat**: A new feature
* **fix**: A bug fix
* **docs**: Documentation only changes
* **style**: Changes that don't affect code meaning (formatting, etc.)
* **refactor**: Code change that neither fixes a bug nor adds a feature
* **perf**: Performance improvements
* **test**: Adding or updating tests
* **chore**: Changes to build process or auxiliary tools

Examples:
```
feat(api): add drug interaction endpoint
fix(ui): correct 3D viewer initialization
docs(readme): update installation instructions
```

### Testing

* Test your changes thoroughly before submitting
* Add tests for new features
* Ensure existing tests pass
* Test on multiple browsers if UI changes are made

## Project Structure

```
MediMatch_AI/
├── app.py              # Main Flask application
├── templates/          # HTML templates
├── static/            # Static files (CSS, JS, images)
├── data/              # Data files
└── notebooks/         # Development notebooks
```

## Questions?

Feel free to open an issue with your question or reach out to the maintainers.

## Recognition

Contributors will be recognized in the project README and release notes.

Thank you for contributing! 🎉

