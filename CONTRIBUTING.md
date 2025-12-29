# Contributing to pfSense Monitor Agent

Thank you for considering contributing to pfSense Monitor Agent! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Create a virtual environment: `python3 -m venv venv`
4. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`

## Development Setup

1. Copy `config.example.json` to `config.json`
2. Fill in your pfSense and Gmail credentials
3. Run the setup: `python3 setup.py`
4. Test the connection: `python3 setup.py test`

## Code Style

- Follow PEP 8 Python style guidelines
- Use type hints where appropriate
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Use meaningful variable and function names

## Testing

Before submitting a pull request:

1. Test with your pfSense installation
2. Verify email alerts work correctly
3. Check that logging output is clear and helpful
4. Test error conditions (network failures, bad credentials, etc.)

## Submitting Changes

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Test thoroughly
4. Commit with clear, descriptive messages
5. Push to your fork
6. Submit a pull request

## Pull Request Guidelines

- Provide a clear description of the changes
- Reference any related issues
- Include screenshots if UI changes are involved
- Ensure all tests pass
- Update documentation if needed

## Reporting Issues

When reporting issues, please include:

- pfSense version
- Python version
- Operating system
- Complete error messages
- Steps to reproduce
- Configuration (remove sensitive data)

## Feature Requests

We welcome feature requests! Please:

- Check if the feature already exists
- Describe the use case clearly
- Explain why it would be valuable
- Consider if it fits the project's scope

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Maintain a professional tone

## Questions?

Feel free to open an issue for questions about contributing or using the project.