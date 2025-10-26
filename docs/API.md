# API Documentation

## SkillsClient

The main client class for interacting with BAML-Anthropic Skills integration.

### Constructor

```python
SkillsClient(api_key: Optional[str] = None, default_model: str = "claude-sonnet-4-20250514")
```

**Parameters:**
- `api_key`: Anthropic API key (defaults to `ANTHROPIC_API_KEY` environment variable)
- `default_model`: Model to use for Skills-enabled requests

**Example:**
```python
from skills_wrapper import SkillsClient

client = SkillsClient()  # Uses env var
client = SkillsClient(api_key="sk-ant-...")  # Explicit key
client = SkillsClient(default_model="claude-3-5-haiku-20241022")  # Different model
```

### Methods

#### `call_with_skills(prompt, skills, **kwargs)`

Call Anthropic API with Skills injection (synchronous).

**Parameters:**
- `prompt` (str): The prompt text
- `skills` (List[SkillConfig]): List of skills to enable
- `**kwargs`: Additional parameters
  - `max_tokens` (int): Maximum tokens to generate (default: 8192)
  - `task_id` (str): Task identifier for container caching

**Returns:** Anthropic response object

**Example:**
```python
skills = [SkillConfig(skill_type="PDF", skill_id="pdf", version="latest")]
response = client.call_with_skills("Analyze this PDF", skills)
```

#### `call_with_skills_async(prompt, skills, **kwargs)`

Async version of `call_with_skills`.

**Example:**
```python
response = await client.call_with_skills_async("Analyze this PDF", skills)
```

#### `stream_with_skills(prompt, skills, **kwargs)`

Stream responses with Skills support (async generator).

**Parameters:**
- `prompt` (str): The prompt text
- `skills` (List[SkillConfig]): List of skills to enable
- `**kwargs`: Additional parameters

**Yields:** `StreamingUpdate` objects

**Example:**
```python
async for update in client.stream_with_skills(prompt, skills):
    if update.type == "content":
        print(update.content, end="")
    elif update.type == "pause":
        print(f"\nPaused: {update.container_id}")
```

#### `analyze_document(file_content, questions)`

Convenience method for document analysis.

**Parameters:**
- `file_content` (str): File ID or content
- `questions` (List[Dict]): Questions to answer about the document

**Returns:** Analysis results

**Example:**
```python
questions = [
    {"question": "What is the main topic?", "context": None},
    {"question": "What is the budget?", "context": "Financial section"}
]
result = await client.analyze_document("file_id", questions)
```

#### `analyze_dataset(data_source, analysis_type, focus_areas)`

Convenience method for data analysis.

**Parameters:**
- `data_source` (str): Data source reference
- `analysis_type` (str): Type of analysis ("TREND_ANALYSIS", "STATISTICAL_SUMMARY", etc.)
- `focus_areas` (List[str]): Areas to focus on

**Returns:** Analysis results

**Example:**
```python
result = await client.analyze_dataset(
    "sales_data.csv",
    "TREND_ANALYSIS",
    ["monthly growth", "seasonal patterns"]
)
```

## Types

### SkillConfig

Configuration for an Anthropic Skill.

**Python:**
```python
@dataclass
class SkillConfig:
    skill_type: str
    skill_id: str
    version: str = "latest"
```

**TypeScript:**
```typescript
interface SkillConfig {
  skillType: string;
  skillId: string;
  version?: string;
}
```

**Example:**
```python
skill = SkillConfig(
    skill_type="PDF",
    skill_id="pdf",
    version="latest"
)
```

### StreamingUpdate

Update from streaming skill invocation.

**Python:**
```python
@dataclass
class StreamingUpdate:
    type: Literal["content", "pause", "complete", "error"]
    content: Optional[str] = None
    container_id: Optional[str] = None
    error: Optional[str] = None
```

**TypeScript:**
```typescript
interface StreamingUpdate {
  type: 'content' | 'pause' | 'complete' | 'error';
  content?: string;
  containerId?: string;
  error?: string;
}
```

## BAML Functions

### AnalyzeDocument

Analyze a document using PDF/DOCX skills.

**Signature:**
```baml
function AnalyzeDocument(
    file_content: string,
    questions: DocumentQuestion[]
) -> DocumentAnalysisResult
```

**Input Types:**
```baml
class DocumentQuestion {
    question string
    context string?
}
```

**Output Type:**
```baml
class DocumentAnalysisResult {
    answers DocumentAnswer[]
    summary string
    key_findings string[]
    file_metadata map<string, string>
}

class DocumentAnswer {
    question string
    answer string
    page_number int?
    confidence float
}
```

### AnalyzeDataset

Analyze a dataset using data processing skills.

**Signature:**
```baml
function AnalyzeDataset(
    data_source: string,
    analysis_type: AnalysisType,
    focus_areas: string[]
) -> DataAnalysisResult
```

**Input Types:**
```baml
enum AnalysisType {
    TREND_ANALYSIS
    STATISTICAL_SUMMARY
    COMPARATIVE_ANALYSIS
    PREDICTIVE_INSIGHTS
}
```

**Output Type:**
```baml
class DataAnalysisResult {
    analysis_type AnalysisType
    insights DataInsight[]
    summary string
    visualizations string[]
}

class DataInsight {
    insight string
    supporting_data string
    confidence float
}
```

### MultiSkillAgent

Multi-skill agent for complex workflows.

**Signature:**
```baml
function MultiSkillAgent(task: AgentTask) -> AgentResult
```

**Input Type:**
```baml
class AgentTask {
    task_description string
    required_skills SkillConfig[]
    max_iterations int
}
```

**Output Type:**
```baml
class AgentResult {
    task_summary string
    steps AgentStep[]
    final_output string
    skills_invoked SkillType[]
    total_iterations int
}
```

## Available Skills

### PDF Skill
- **skill_id**: `"pdf"`
- **Capabilities**: Read, extract, and analyze PDF documents
- **Supported Operations**: Text extraction, table parsing, metadata reading

### DOCX Skill
- **skill_id**: `"docx"`
- **Capabilities**: Read and analyze Word documents
- **Supported Operations**: Text extraction, formatting preservation, metadata

### XLSX Skill
- **skill_id**: `"xlsx"`
- **Capabilities**: Read, analyze, and create Excel files
- **Supported Operations**: Data extraction, calculations, chart generation

### PPTX Skill
- **skill_id**: `"pptx"`
- **Capabilities**: Read and create PowerPoint presentations
- **Supported Operations**: Slide extraction, content analysis, creation

## Error Handling

### Exception Types

**Python:**
```python
from anthropic import APIError, RateLimitError

try:
    result = await client.call_with_skills_async(prompt, skills)
except RateLimitError:
    # Handle rate limiting
    pass
except APIError as e:
    # Handle API errors
    print(f"Error: {e}")
```

**TypeScript:**
```typescript
try {
  const result = await client.callWithSkills(prompt, skills);
} catch (error) {
  if (error.status === 429) {
    // Handle rate limiting
  } else {
    // Handle other errors
  }
}
```

## Rate Limits

- Anthropic Skills respect standard Anthropic API rate limits
- Additional rate limits may apply to specific skills
- Implement exponential backoff for retries

## Beta Features

Skills API is currently in beta. Features may change:
- Beta headers required: `skills-2025-10-02`, `code-execution-2025-08-25`, `files-api-2025-04-14`
- Container management may evolve
- New skills may be added

## Support

- **Documentation**: See [SETUP.md](SETUP.md), [EXAMPLES.md](EXAMPLES.md), [BEST_PRACTICES.md](BEST_PRACTICES.md)
- **Issues**: GitHub Issues
- **BAML Docs**: https://docs.boundaryml.com
- **Anthropic Docs**: https://docs.anthropic.com
