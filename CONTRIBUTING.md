# Contributing to Markov Chain Generator

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## How to Contribute

### Reporting Issues

- Use the GitHub issue tracker
- Clearly describe the issue including steps to reproduce
- Include Python version and environment details
- Add code samples if relevant

### Suggesting Enhancements

- Open an issue with the "enhancement" label
- Clearly describe the proposed feature
- Explain why it would be useful
- Provide examples if possible

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Test your changes thoroughly
5. Commit with clear messages (`git commit -m "Add feature: description"`)
6. Push to your fork (`git push origin feature/your-feature-name`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 style guidelines
- Use clear, descriptive variable names
- Add docstrings to all functions
- Include comments for complex logic
- Keep functions focused and modular

### Testing

- Test with different Markov chain orders (1, 2, 3, etc.)
- Verify that Rule 1 and Rule 2 are properly enforced
- Check edge cases (empty sequences, single element, etc.)

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/markov-chain-testing.git
cd markov-chain-testing

# Create a virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Jupyter (if needed)
pip install jupyter notebook
```

## Ideas for Contributions

- Add validation functions to check rule compliance
- Implement saving/loading trained models
- Add visualization of state transition graphs
- Create performance benchmarks
- Add support for non-numeric sequences (text, etc.)
- Implement smoothing techniques for sparse data
- Add model evaluation metrics

## Questions?

Feel free to open an issue with the "question" label.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Welcome newcomers and help them learn
