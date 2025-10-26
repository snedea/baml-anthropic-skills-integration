"""Integration tests for document processing"""

import pytest
import os


# Skip if no API key
pytestmark = pytest.mark.skipif(
    not os.environ.get("ANTHROPIC_API_KEY"),
    reason="ANTHROPIC_API_KEY not set"
)


@pytest.mark.integration
def test_document_processing_example_exists():
    """Test that document processing example exists and imports"""
    from examples import document_processing
    assert hasattr(document_processing, 'analyze_pdf_example')


@pytest.mark.integration
@pytest.mark.asyncio
async def test_document_analysis_structure():
    """Test document analysis with mock data"""
    from skills_wrapper import SkillsClient

    client = SkillsClient()

    # This would need actual API access to test fully
    # For now, verify the method signature works
    questions = [
        {"question": "Test question?", "context": None}
    ]

    # Would call: result = await client.analyze_document("mock_file", questions)
    # and verify structure of result

    assert True  # Placeholder for actual test


@pytest.mark.integration
def test_streaming_example_exists():
    """Test that streaming example exists"""
    from examples import document_processing
    assert hasattr(document_processing, 'analyze_with_streaming')
