# Contributing to NFT Minting Intelligence Platform

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## 🤝 Code of Conduct

- Be respectful and inclusive
- Welcome diverse perspectives
- Focus on constructive feedback
- Report issues professionally
- No harassment or discrimination

## 🎯 How to Contribute

### 1. Report Bugs

Found a bug? Please report it!

**Before submitting:**
- Check if the bug has already been reported
- Try to reproduce it consistently
- Gather relevant information

**Submit via GitHub Issues:**
```
Title: [BUG] Brief description
Description:
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, Python version, etc.)
- Screenshots/logs if applicable
```

### 2. Suggest Features

Have an idea? We'd love to hear it!

**Submit via GitHub Issues:**
```
Title: [FEATURE] Brief description
Description:
- Problem statement
- Proposed solution
- Alternative approaches
- Use cases
- Potential impact
```

### 3. Submit Code Changes

### Prerequisites
- Python 3.10+
- Node.js 16+
- Git
- GitHub account

### Development Setup

1. **Fork the repository**
```bash
# Click "Fork" on GitHub
```

2. **Clone your fork**
```bash
git clone https://github.com/YOUR_USERNAME/nft-minting-platform.git
cd nft-minting-platform
```

3. **Add upstream remote**
```bash
git remote add upstream https://github.com/ORIGINAL_OWNER/nft-minting-platform.git
```

4. **Create feature branch**
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

5. **Setup development environment**
```bash
# Backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies

# Frontend
cd frontend
npm install
```

### Making Changes

#### Backend Changes

1. **Follow code style**
```python
# Use PEP 8 style guide
# Use type hints
# Write docstrings

def calculate_hype_score(mint_data: Dict[str, Any]) -> float:
    """
    Calculate hype score for a mint.
    
    Args:
        mint_data: Mint data dictionary
    
    Returns:
        Hype score between 0 and 100
    """
    pass
```

2. **Write tests**
```python
# tests/test_hype_scorer.py
import pytest
from backend.utils import HypeScorer

def test_calculate_hype_score():
    mint_data = {
        'social_mentions': 1000,
        'twitter_followers': 50000,
        'discord_members': 10000,
        'team_verified': True,
    }
    score = HypeScorer.calculate_hype_score(mint_data)
    assert 0 <= score <= 100
```

3. **Run tests**
```bash
pytest tests/
pytest tests/ --cov=backend  # With coverage
```

4. **Check code quality**
```bash
# Install linters
pip install flake8 black pylint

# Run linters
flake8 backend/
black backend/
pylint backend/
```

#### Frontend Changes

1. **Follow React best practices**
```javascript
// Use functional components
// Use hooks
// Write meaningful component names
// Add PropTypes or TypeScript

function MintCard({ mint }) {
  return (
    <div className="card">
      {/* Component JSX */}
    </div>
  );
}

MintCard.propTypes = {
  mint: PropTypes.shape({
    id: PropTypes.string.required,
    projectName: PropTypes.string.required,
  }).required,
};
```

2. **Use Tailwind CSS**
```javascript
// Use Tailwind classes
<div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
  {/* Content */}
</div>
```

3. **Test components**
```javascript
// tests/MintCard.test.js
import { render, screen } from '@testing-library/react';
import MintCard from '../components/MintCard';

test('renders mint card', () => {
  const mint = { id: '1', projectName: 'Test' };
  render(<MintCard mint={mint} />);
  expect(screen.getByText('Test')).toBeInTheDocument();
});
```

4. **Run tests**
```bash
npm test
npm run build  # Check for build errors
```

### Commit Guidelines

```bash
# Use clear, descriptive commit messages
git commit -m "feat: add hype score calculation for mints"
git commit -m "fix: resolve database connection timeout issue"
git commit -m "docs: update API documentation"
git commit -m "refactor: simplify alert trigger logic"
git commit -m "test: add unit tests for sentiment analyzer"

# Format: <type>: <subject>
# Types: feat, fix, docs, refactor, test, chore, perf
```

### Push and Create Pull Request

1. **Sync with upstream**
```bash
git fetch upstream
git rebase upstream/main
```

2. **Push to your fork**
```bash
git push origin feature/your-feature-name
```

3. **Create Pull Request**
- Go to GitHub
- Click "New Pull Request"
- Select your branch
- Fill in the PR template
- Submit

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Related Issues
Closes #123

## Changes Made
- Change 1
- Change 2
- Change 3

## Testing
- [ ] Unit tests added
- [ ] Integration tests added
- [ ] Manual testing completed

## Screenshots (if applicable)
[Add screenshots]

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tests pass locally
```

## 📋 Code Review Process

1. **Automated Checks**
   - Tests must pass
   - Code coverage maintained
   - Linting checks pass

2. **Manual Review**
   - Code quality assessment
   - Architecture review
   - Security review
   - Documentation review

3. **Feedback**
   - Constructive comments
   - Suggestions for improvement
   - Approval or requested changes

4. **Merge**
   - Squash and merge for cleaner history
   - Delete feature branch

## 🎨 Style Guide

### Python
```python
# PEP 8 compliant
# 4 spaces indentation
# Max line length: 100 characters
# Use type hints
# Write docstrings

from typing import Dict, List, Optional

def process_mints(mints: List[Dict]) -> Optional[str]:
    """Process NFT mints and return summary."""
    if not mints:
        return None
    
    return f"Processed {len(mints)} mints"
```

### JavaScript/React
```javascript
// Use camelCase for variables and functions
// Use PascalCase for components
// Use const by default
// Use arrow functions
// Add JSDoc comments

/**
 * Calculate total mint value
 * @param {Array} mints - Array of mint objects
 * @returns {number} Total value
 */
const calculateTotalValue = (mints) => {
  return mints.reduce((sum, mint) => sum + mint.price, 0);
};
```

### CSS/Tailwind
```css
/* Use Tailwind classes */
/* Avoid custom CSS when possible */
/* Use responsive prefixes */

<div className="p-4 md:p-6 lg:p-8">
  <h1 className="text-2xl md:text-3xl font-bold">Title</h1>
</div>
```

## 📚 Documentation

### Update Documentation When:
- Adding new features
- Changing API endpoints
- Modifying configuration
- Fixing bugs (if docs are affected)

### Documentation Files:
- **README.md** - Main documentation
- **API.md** - API reference
- **DEPLOYMENT.md** - Deployment guide
- **QUICKSTART.md** - Quick start guide
- **Docstrings** - Code documentation

## 🧪 Testing Guidelines

### Backend Tests
```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_hype_scorer.py

# Run with coverage
pytest --cov=backend tests/

# Run with verbose output
pytest -v tests/
```

### Frontend Tests
```bash
# Run all tests
npm test

# Run specific test
npm test -- MintCard.test.js

# Run with coverage
npm test -- --coverage
```

### Test Coverage Requirements
- Minimum 80% coverage for new code
- 100% coverage for critical functions
- All public APIs must have tests

## 🔒 Security

### Security Issues
- **Do NOT** open public issues for security vulnerabilities
- Email: security@nftintelligence.io
- Include: Description, steps to reproduce, impact

### Security Guidelines
- Never commit API keys or secrets
- Use environment variables
- Validate all inputs
- Sanitize outputs
- Use HTTPS
- Keep dependencies updated

## 📦 Dependency Management

### Adding Dependencies

**Backend:**
```bash
pip install package-name
pip freeze > requirements.txt
```

**Frontend:**
```bash
npm install package-name
npm install --save-dev dev-package-name
```

### Updating Dependencies
```bash
# Backend
pip install --upgrade package-name

# Frontend
npm update package-name
```

### Security Updates
```bash
# Backend
pip list --outdated
pip install --upgrade pip setuptools wheel

# Frontend
npm audit
npm audit fix
```

## 🚀 Release Process

1. **Version Bump**
   - Update version in `__init__.py` and `package.json`
   - Follow semantic versioning

2. **Changelog**
   - Update CHANGELOG.md
   - Document all changes

3. **Tag Release**
   ```bash
   git tag -a v1.0.0 -m "Release version 1.0.0"
   git push origin v1.0.0
   ```

4. **Deploy**
   - Follow DEPLOYMENT.md
   - Test in staging
   - Deploy to production

## 💬 Communication

- **GitHub Issues** - Bug reports and feature requests
- **GitHub Discussions** - General questions and ideas
- **Discord** - Community chat
- **Email** - security@nftintelligence.io

## 🏆 Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Mentioned in release notes
- Recognized in documentation
- Invited to community calls

## 📖 Additional Resources

- [Git Workflow](https://guides.github.com/introduction/flow/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [React Best Practices](https://react.dev/learn)
- [Tailwind CSS Docs](https://tailwindcss.com/docs)

## ❓ Questions?

- Check existing issues and discussions
- Review documentation
- Ask in GitHub Discussions
- Contact maintainers

---

Thank you for contributing! 🎉

**Last Updated**: December 2025
