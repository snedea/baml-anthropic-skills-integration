"""Integration tests for multi-skill agent"""

import pytest
import os


pytestmark = pytest.mark.skipif(
    not os.environ.get("ANTHROPIC_API_KEY"),
    reason="ANTHROPIC_API_KEY not set"
)


@pytest.mark.integration
def test_multi_skill_examples_exist():
    """Test that multi-skill agent examples exist"""
    from examples import multi_skill_agent
    assert hasattr(multi_skill_agent, 'quarterly_report_agent')
    assert hasattr(multi_skill_agent, 'document_comparison_agent')
    assert hasattr(multi_skill_agent, 'adaptive_agent_example')


@pytest.mark.integration
def test_skill_config_multiple_types():
    """Test creating skill configs for multiple skill types"""
    from skills_wrapper import SkillConfig

    skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="latest"),
        SkillConfig(skill_type="XLSX", skill_id="xlsx", version="latest"),
        SkillConfig(skill_type="DOCX", skill_id="docx", version="latest")
    ]

    assert len(skills) == 3
    assert {s.skill_type for s in skills} == {"PDF", "XLSX", "DOCX"}
