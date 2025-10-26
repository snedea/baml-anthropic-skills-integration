"""Unit tests for SkillsClient"""

import pytest
from skills_wrapper import SkillsClient, SkillConfig


def test_client_initialization():
    """Test that SkillsClient initializes correctly"""
    client = SkillsClient(api_key="test_key")
    assert client.api_key == "test_key"
    assert client.default_model == "claude-sonnet-4-20250514"


def test_client_custom_model():
    """Test client with custom model"""
    client = SkillsClient(api_key="test_key", default_model="claude-3-5-haiku-20241022")
    assert client.default_model == "claude-3-5-haiku-20241022"


def test_skill_config_creation():
    """Test SkillConfig dataclass"""
    skill = SkillConfig(
        skill_type="PDF",
        skill_id="pdf",
        version="latest"
    )
    assert skill.skill_type == "PDF"
    assert skill.skill_id == "pdf"
    assert skill.version == "latest"


def test_build_skills_extra_body():
    """Test building extra_body parameter"""
    client = SkillsClient(api_key="test_key")

    skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="latest"),
        SkillConfig(skill_type="XLSX", skill_id="xlsx", version="latest")
    ]

    extra_body = client._build_skills_extra_body(skills)

    assert "container" in extra_body
    assert "skills" in extra_body["container"]
    assert len(extra_body["container"]["skills"]) == 2

    # Check first skill
    assert extra_body["container"]["skills"][0]["type"] == "anthropic"
    assert extra_body["container"]["skills"][0]["skill_id"] == "pdf"
    assert extra_body["container"]["skills"][0]["version"] == "latest"


def test_container_cache():
    """Test container ID caching"""
    client = SkillsClient(api_key="test_key")

    # Initially empty
    assert len(client.container_cache) == 0

    # Add a container ID
    client.container_cache["task_1"] = "container_abc123"
    assert client.container_cache["task_1"] == "container_abc123"


@pytest.mark.asyncio
async def test_analyze_document_signature():
    """Test analyze_document method signature"""
    client = SkillsClient(api_key="test_key")

    # This would require mocking the API call
    # For now, just verify the method exists
    assert hasattr(client, 'analyze_document')
    assert callable(client.analyze_document)


@pytest.mark.asyncio
async def test_analyze_dataset_signature():
    """Test analyze_dataset method signature"""
    client = SkillsClient(api_key="test_key")

    # Verify method exists
    assert hasattr(client, 'analyze_dataset')
    assert callable(client.analyze_dataset)


def test_multiple_skill_configs():
    """Test creating multiple skill configurations"""
    skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="v1.0"),
        SkillConfig(skill_type="DOCX", skill_id="docx", version="v1.0"),
        SkillConfig(skill_type="PPTX", skill_id="pptx", version="latest"),
        SkillConfig(skill_type="XLSX", skill_id="xlsx", version="latest")
    ]

    assert len(skills) == 4
    assert all(isinstance(s, SkillConfig) for s in skills)
    assert skills[0].skill_type == "PDF"
    assert skills[3].skill_type == "XLSX"
