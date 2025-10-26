# Setup Guide

## Prerequisites

- **Python 3.8+** or **Node.js 18+**
- **Anthropic API Key** with Skills beta access
- **BAML CLI**: `pip install baml-py` or `npm install -g @boundaryml/baml`

## Installation

### Python Setup

```bash
# Navigate to Python directory
cd python

# Install dependencies
pip install -e .

# Or with poetry
poetry install

# Install dev dependencies
pip install -e ".[dev]"
```

### TypeScript Setup

```bash
# Navigate to TypeScript directory
cd typescript

# Install dependencies
npm install

# Build TypeScript
npm run build
```

## Environment Configuration

1. **Copy environment template**:
```bash
cp .env.template .env
```

2. **Edit .env and add your API key**:
```bash
ANTHROPIC_API_KEY=your_api_key_here
```

3. **Optional settings**:
```bash
DEBUG=true
LOG_LEVEL=info
MAX_TOKENS_DEFAULT=8192
```

## Generate BAML Clients

From the project root:

```bash
baml-cli generate --from baml_src
```

This generates type-safe client code in:
- `python/src/baml_client/`
- `typescript/src/baml_client/`

## Verify Installation

### Python

```bash
cd python
python -c "from skills_wrapper import SkillsClient; print('✓ Installation successful')"
```

### TypeScript

```bash
cd typescript
npm run build
node -e "const { SkillsClient } = require('./dist/skillsWrapper'); console.log('✓ Installation successful')"
```

## Running Tests

### Python

```bash
cd python
pytest                    # Run all tests
pytest tests/test_skills_client.py  # Run specific test
pytest -v --cov=src      # With coverage
```

### TypeScript

```bash
cd typescript
npm test                 # Run all tests
npm run test:watch      # Watch mode
npm run test:coverage   # With coverage
```

## Troubleshooting

### "Module not found" errors

**Python**:
- Ensure you're in a virtual environment
- Run `pip install -e .` from python/ directory

**TypeScript**:
- Run `npm install` from typescript/ directory
- Run `npm run build` to compile TypeScript

### "BAML client not found" errors

- Run `baml-cli generate --from baml_src` from project root
- Check that `baml_client` directories were created

### "API key not set" errors

- Verify `.env` file exists with `ANTHROPIC_API_KEY`
- Or set environment variable: `export ANTHROPIC_API_KEY='your-key'`

### Skills beta access issues

- Ensure your Anthropic API key has Skills beta access
- Contact Anthropic support to request access

## Next Steps

- Read [EXAMPLES.md](EXAMPLES.md) for usage examples
- Review [BEST_PRACTICES.md](BEST_PRACTICES.md) for production guidance
- Check [API.md](API.md) for complete API reference
