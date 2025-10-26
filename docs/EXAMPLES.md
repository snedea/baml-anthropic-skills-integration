# Examples Guide

## Overview

This guide provides detailed walkthroughs of the three main examples:
1. Document Processing
2. Data Analysis
3. Multi-Skill Agent

## Example 1: Document Processing

### Use Case
Analyze PDF or DOCX documents with structured question answering.

### Python Implementation

```python
from skills_wrapper import SkillsClient

client = SkillsClient()

# Define questions
questions = [
    {"question": "What is the main topic?", "context": None},
    {"question": "What is the budget?", "context": "Financial section"}
]

# Analyze document
result = await client.analyze_document(
    file_content="file_id_from_files_api",
    questions=questions
)

print(result)
```

### TypeScript Implementation

```typescript
import { SkillsClient } from './skillsWrapper';

const client = new SkillsClient();

const questions = [
  { question: 'What is the main topic?' },
  { question: 'What is the budget?', context: 'Financial section' }
];

const result = await client.analyzeDocument('file_id', questions);
console.log(result);
```

### Key Features
- Multi-format support (PDF, DOCX)
- Structured question/answer format
- Confidence scores for each answer
- Page number references

## Example 2: Data Analysis

### Use Case
Perform statistical analysis on CSV/Excel datasets.

### Python Implementation

```python
client = SkillsClient()

result = await client.analyze_dataset(
    data_source="sales_data.csv",
    analysis_type="TREND_ANALYSIS",
    focus_areas=["monthly growth", "seasonal patterns"]
)

for insight in result.insights:
    print(f"{insight.insight} (confidence: {insight.confidence})")
```

### TypeScript Implementation

```typescript
const client = new SkillsClient();

const result = await client.analyzeDataset(
  'sales_data.csv',
  'TREND_ANALYSIS',
  ['monthly growth', 'seasonal patterns']
);

result.insights.forEach(insight => {
  console.log(`${insight.insight} (${insight.confidence})`);
});
```

### Analysis Types
- `TREND_ANALYSIS`: Identify trends over time
- `STATISTICAL_SUMMARY`: Descriptive statistics
- `COMPARATIVE_ANALYSIS`: Compare datasets
- `PREDICTIVE_INSIGHTS`: Forecast future trends

## Example 3: Multi-Skill Agent

### Use Case
Orchestrate multiple skills for complex workflows.

### Python Implementation

```python
from skills_wrapper import SkillsClient, SkillConfig

client = SkillsClient()

skills = [
    SkillConfig(skill_type="PDF", skill_id="pdf", version="latest"),
    SkillConfig(skill_type="XLSX", skill_id="xlsx", version="latest")
]

prompt = """Analyze Q4 report PDF and create Excel summary.

Steps:
1. Extract key metrics from PDF
2. Create Excel file with trends
3. Add visualizations"""

result = await client.call_with_skills_async(prompt, skills)
```

### TypeScript Implementation

```typescript
const client = new SkillsClient();

const skills = [
  { skillType: 'PDF', skillId: 'pdf', version: 'latest' },
  { skillType: 'XLSX', skillId: 'xlsx', version: 'latest' }
];

const prompt = `Analyze Q4 report PDF and create Excel summary...`;

const result = await client.callWithSkills(prompt, skills);
```

### Progressive Disclosure Pattern

The agent starts with minimal skills and requests more as needed:

```python
# Start with basic skills
basic_skills = [SkillConfig(skill_type="PDF", skill_id="pdf")]

result = await client.call_with_skills_async(task, basic_skills)

# If result.stop_reason == "pause_turn":
#   Agent needs more skills - continue with expanded skills
```

## Streaming Examples

### Python Streaming

```python
async for update in client.stream_with_skills(prompt, skills):
    if update.type == "content":
        print(update.content, end="", flush=True)
    elif update.type == "pause":
        print(f"\n[Skill executing - Container: {update.container_id}]")
    elif update.type == "complete":
        print("\n[Done]")
```

### TypeScript Streaming

```typescript
for await (const update of client.streamWithSkills(prompt, skills)) {
  if (update.type === 'content') {
    process.stdout.write(update.content || '');
  } else if (update.type === 'pause') {
    console.log(`\n[Paused - ${update.containerId}]`);
  }
}
```

## Running Examples

### Python

```bash
cd python/src/examples

# Run individual examples
python document_processing.py
python data_analysis.py
python multi_skill_agent.py
```

### TypeScript

```bash
cd typescript

# Using npm scripts
npm run example:document
npm run example:data
npm run example:agent

# Or directly with ts-node
ts-node src/examples/documentProcessing.ts
```

## Common Patterns

### Error Handling

```python
try:
    result = await client.analyze_document(file, questions)
except Exception as e:
    if "rate_limit" in str(e):
        # Handle rate limiting
    elif "skill_execution_failed" in str(e):
        # Handle skill failure
    else:
        # General error handling
```

### Container ID Reuse

```python
# First call
result1 = await client.call_with_skills_async(prompt, skills, task_id="task_1")

# Get container ID for continuation
container_id = client.container_cache.get("task_1")

# Continue with same container
result2 = await client.call_with_skills_async(
    continuation_prompt,
    skills,
    task_id="task_1",  # Reuses container
    container_id=container_id
)
```

## Tips and Best Practices

1. **Start Simple**: Begin with single-skill tasks before multi-skill workflows
2. **Use Streaming**: For long-running operations, stream for better UX
3. **Cache Containers**: Reuse container IDs for multi-turn operations
4. **Handle Errors**: Skill execution can fail - always have fallbacks
5. **Monitor Costs**: Skills incur additional API costs - track usage

## Next Steps

- Review [BEST_PRACTICES.md](BEST_PRACTICES.md) for production deployment
- Check [API.md](API.md) for complete API documentation
