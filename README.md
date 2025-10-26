# BAML-Anthropic Skills Integration

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Production-ready integration between [BAML](https://github.com/BoundaryML/baml) (BoundaryML's type-safe prompting framework) and [Anthropic Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).

## Overview

This project demonstrates how to combine BAML's type-safe LLM function generation with Anthropic's Agent Skills system to build intelligent agents with real-world capabilities. BAML provides compile-time type safety and structured outputs, while Agent Skills extend Claude with document processing (PDF, DOCX, PPTX), data analysis (Excel), and code execution capabilities.

## Features

✅ **Type-Safe Skills Integration**: BAML's type system ensures skills are invoked with validated inputs
✅ **Progressive Disclosure**: Skills are loaded dynamically based on task requirements
✅ **Streaming Support**: Real-time updates with proper `pause_turn` handling
✅ **Multi-Turn Operations**: Container ID reuse for complex skill workflows
✅ **Comprehensive Examples**: Document processing, data analysis, and multi-skill agents
✅ **Dual Implementation**: Complete Python and TypeScript implementations
✅ **Production Ready**: Error handling, retry policies, and cost management

## Quick Start

### Prerequisites

- Python 3.8+ or Node.js 18+
- Anthropic API key with Skills beta access
- BAML CLI installed: `pip install baml-py` or `npm install @boundaryml/baml`

### Installation

**Python**:
```bash
cd python
pip install -e .
cp ../.env.template .env
# Edit .env and add your ANTHROPIC_API_KEY
```

**TypeScript**:
```bash
cd typescript
npm install
cp ../.env.template .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### Generate BAML Clients

```bash
# From project root
baml-cli generate
```

This generates type-safe client code in:
- `python/src/baml_client/`
- `typescript/src/baml_client/`

### Run Examples

**Python - Document Processing**:
```python
from skills_wrapper import SkillsClient

client = SkillsClient()

result = await client.analyze_document_async(
    file_content="<file_id_from_anthropic_files_api>",
    questions=[
        {"question": "What is the total budget?", "context": "Q4 2024"},
        {"question": "Who are the key stakeholders?"}
    ]
)

print(f"Summary: {result.summary}")
for answer in result.answers:
    print(f"Q: {answer.question}")
    print(f"A: {answer.answer} (confidence: {answer.confidence})")
```

**TypeScript - Data Analysis**:
```typescript
import { SkillsClient } from './skillsWrapper';

const client = new SkillsClient();

const result = await client.analyzeDataset(
  'sales_data.csv',
  'TREND_ANALYSIS',
  ['monthly growth', 'seasonal patterns']
);

console.log(`Summary: ${result.summary}`);
result.insights.forEach(insight => {
  console.log(`- ${insight.insight} (${insight.confidence})`);
});
```

## Architecture

```
Application Layer (Examples)
         ↓
Skills Wrapper Layer (Type-safe skill invocation)
         ↓
BAML Generated Client (Auto-generated from .baml files)
         ↓
Anthropic SDK (Messages API + Skills Beta)
         ↓
Claude API + Skills Execution Environment
```

The integration uses a two-layer architecture:
1. **BAML Layer**: Defines type-safe prompts and structured outputs in `.baml` files
2. **Wrapper Layer**: Injects Skills configuration via Anthropic SDK's `extra_body` parameter

This design maintains BAML's type safety while enabling Skills' progressive disclosure pattern.

## Project Structure

```
baml-anthropic-skills/
├── baml_src/              # BAML configuration
│   ├── clients.baml       # LLM client definitions
│   ├── types.baml         # Type definitions
│   ├── functions.baml     # BAML functions
│   └── tests.baml         # BAML unit tests
├── python/                # Python implementation
│   ├── src/
│   │   ├── skills_wrapper/  # Skills integration layer
│   │   └── examples/        # Example applications
│   └── tests/             # Test suite
├── typescript/            # TypeScript implementation
│   ├── src/
│   │   ├── skillsWrapper/   # Skills integration layer
│   │   └── examples/        # Example applications
│   └── tests/             # Test suite
└── docs/                  # Detailed documentation
```

## Examples

### 1. Document Processing
Analyze PDF/DOCX documents with structured question answering:
- Extract specific information from documents
- Multi-format support (PDF, DOCX)
- Confidence scores for answers
- Page number references

See: [`python/src/examples/document_processing.py`](python/src/examples/document_processing.py)

### 2. Data Analysis
Perform statistical analysis on datasets:
- Trend analysis on CSV/Excel files
- Generate actionable insights
- Recommend visualizations
- Confidence-weighted results

See: [`typescript/src/examples/dataAnalysis.ts`](typescript/src/examples/dataAnalysis.ts)

### 3. Multi-Skill Agent
Orchestrate multiple skills for complex workflows:
- Progressive skill disclosure
- Multi-turn operations with state management
- Dynamic skill selection based on task
- Step-by-step reasoning

See: [`python/src/examples/multi_skill_agent.py`](python/src/examples/multi_skill_agent.py)

## Documentation

- **[Setup Guide](docs/SETUP.md)**: Detailed installation and configuration
- **[Examples Guide](docs/EXAMPLES.md)**: In-depth example walkthroughs
- **[Best Practices](docs/BEST_PRACTICES.md)**: Production deployment guidelines
- **[API Documentation](docs/API.md)**: Complete API reference

## Testing

**Python**:
```bash
cd python
pytest                          # Run all tests
pytest tests/test_skills_client.py  # Unit tests only
pytest -v --cov=src            # With coverage
```

**TypeScript**:
```bash
cd typescript
npm test                        # Run all tests
npm run test:watch             # Watch mode
npm run test:coverage          # With coverage
```

## Technologies

- **[BAML](https://github.com/BoundaryML/baml)** v0.211.2 - Type-safe prompting framework
- **[Anthropic SDK](https://github.com/anthropics/anthropic-sdk-python)** - Claude API with Skills beta
- **Claude Sonnet 4** - Latest Claude model with Skills support
- **Agent Skills**: PDF, DOCX, PPTX, Excel processing capabilities

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Submit a pull request

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Credits

🤖 Built autonomously by [Context Foundry](https://contextfoundry.dev)

## Support

- **Issues**: [GitHub Issues](https://github.com/snedea/baml-anthropic-skills-integration/issues)
- **BAML Docs**: https://docs.boundaryml.com
- **Anthropic Skills**: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

---

**Note**: This project uses Anthropic's Skills beta API. Ensure you have beta access enabled for your API key.
