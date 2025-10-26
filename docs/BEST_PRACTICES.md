# Best Practices

## Production Deployment

### Security

#### API Key Management
- **Never commit API keys** to version control
- Use environment variables or secret management services (AWS Secrets Manager, Azure Key Vault, etc.)
- Rotate API keys regularly
- Use different keys for development, staging, and production

```python
# ✓ Good
api_key = os.environ.get("ANTHROPIC_API_KEY")
client = SkillsClient(api_key=api_key)

# ✗ Bad
client = SkillsClient(api_key="sk-ant-api03-...")
```

#### Input Validation
- Sanitize file inputs before passing to Skills
- Validate file sizes and types
- Implement rate limiting for user-facing APIs

### Error Handling

#### Retry Strategy
```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10)
)
async def robust_skill_call(client, prompt, skills):
    return await client.call_with_skills_async(prompt, skills)
```

#### Error Categories
1. **Transient Errors**: Network issues, rate limits → Retry
2. **Skill Execution Errors**: Skill fails → Log and fallback
3. **Invalid Input**: Bad file format → Return error to user

### Performance Optimization

#### Cost Management
```python
# Use cheaper models for non-skill operations
haiku_client = SkillsClient(default_model="claude-3-5-haiku-20241022")

# Use Sonnet only when skills are needed
sonnet_client = SkillsClient(default_model="claude-sonnet-4-20250514")
```

#### Caching
- Cache document analysis results for frequently accessed files
- Reuse container IDs for multi-turn operations
- Implement response caching at application level

#### Batch Processing
```python
# Process multiple documents in parallel
import asyncio

async def process_documents(files):
    tasks = [client.analyze_document(f, questions) for f in files]
    return await asyncio.gather(*tasks, return_exceptions=True)
```

### Monitoring and Observability

#### Logging
```python
import logging

logger = logging.getLogger(__name__)

async def monitored_skill_call(client, prompt, skills):
    logger.info(f"Starting skill call with {len(skills)} skills")
    start_time = time.time()

    try:
        result = await client.call_with_skills_async(prompt, skills)
        duration = time.time() - start_time
        logger.info(f"Skill call completed in {duration:.2f}s")
        return result
    except Exception as e:
        logger.error(f"Skill call failed: {e}")
        raise
```

#### Metrics to Track
- API call latency (p50, p95, p99)
- Skill invocation success rate
- Token usage and costs
- Error rates by skill type
- Container reuse effectiveness

### Testing Strategy

#### Unit Tests
- Test with mocked Anthropic API responses
- Verify type safety and validation logic
- Test error handling paths

#### Integration Tests
```python
@pytest.mark.integration
@pytest.mark.skipif(not os.getenv("ANTHROPIC_API_KEY"), reason="No API key")
async def test_real_skill_invocation():
    client = SkillsClient()
    # Test with small, fast operations
    result = await client.analyze_document("small_test.pdf", [])
    assert result is not None
```

#### E2E Tests
- Test complete workflows with real files
- Verify Skills execute correctly
- Test multi-turn operations

### BAML Best Practices

#### Type Safety
```baml
// Define precise types
class DocumentMetadata {
    title string
    author string
    page_count int
    creation_date string  // Use specific format
}

// Avoid overly generic types
// ✗ Bad: data string
// ✓ Good: structured_data DocumentMetadata
```

#### Prompt Engineering
```baml
function AnalyzeDocument(...) -> Result {
    prompt #"
        {# Clear instructions #}
        You must analyze the document and return structured data.

        {# Specific format requirements #}
        Return confidence scores between 0 and 1.
        Include page numbers for each finding.

        {# Error handling guidance #}
        If information is not found, return null for that field.
    "#
}
```

### Skills-Specific Best Practices

#### Progressive Disclosure
```python
# Start with minimal skills
basic_skills = [SkillConfig(skill_type="PDF", skill_id="pdf")]

result = await client.call_with_skills_async(task, basic_skills)

# Check if more skills needed
if result.stop_reason == "pause_turn":
    # Add Excel skill dynamically
    extended_skills = basic_skills + [
        SkillConfig(skill_type="XLSX", skill_id="xlsx")
    ]
    result = await client.call_with_skills_async(
        continuation,
        extended_skills,
        container_id=result.container_id
    )
```

#### File Upload Best Practices
1. Upload files via Anthropic Files API first
2. Pass file_id to Skills (not raw content)
3. Set appropriate file retention policies
4. Clean up uploaded files after processing

### Deployment Checklist

- [ ] Environment variables configured (API keys, settings)
- [ ] Error handling and retries implemented
- [ ] Logging and monitoring set up
- [ ] Rate limiting configured
- [ ] Costs tracked and alerted
- [ ] Tests passing (unit, integration, E2E)
- [ ] Documentation updated
- [ ] Security audit completed
- [ ] Performance benchmarks met

### Common Pitfalls

#### ❌ Don't
- Commit API keys to git
- Use production keys in development
- Skip error handling
- Ignore rate limits
- Upload large files without chunking
- Forget to clean up container IDs

#### ✅ Do
- Use environment variables
- Separate dev/prod keys
- Implement comprehensive error handling
- Respect rate limits with backoff
- Validate and sanitize inputs
- Cache results when appropriate
- Monitor costs and usage

### Scaling Considerations

#### High-Volume Applications
- Implement connection pooling
- Use async/await for concurrency
- Consider queueing system (Celery, BullMQ)
- Implement circuit breakers
- Monitor token usage closely

#### Multi-Tenant Applications
- Isolate API keys per tenant
- Track usage per tenant for billing
- Implement per-tenant rate limits
- Consider separate containers per tenant

## Support and Resources

- **BAML Docs**: https://docs.boundaryml.com
- **Anthropic Skills**: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- **API Reference**: See [API.md](API.md)
- **GitHub Issues**: Report bugs and request features
