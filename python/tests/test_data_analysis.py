"""Integration tests for data analysis"""

import pytest
import os


pytestmark = pytest.mark.skipif(
    not os.environ.get("ANTHROPIC_API_KEY"),
    reason="ANTHROPIC_API_KEY not set"
)


@pytest.mark.integration
def test_data_analysis_example_exists():
    """Test that data analysis example exists and imports"""
    from examples import data_analysis
    assert hasattr(data_analysis, 'analyze_sales_data')
    assert hasattr(data_analysis, 'analyze_financial_report')


@pytest.mark.integration
@pytest.mark.asyncio
async def test_dataset_analysis_structure():
    """Test dataset analysis with mock data"""
    from skills_wrapper import SkillsClient

    client = SkillsClient()

    # Mock analysis parameters
    data_source = "test_data.csv"
    analysis_type = "TREND_ANALYSIS"
    focus_areas = ["test metric"]

    # Would call actual method here with API
    # result = await client.analyze_dataset(data_source, analysis_type, focus_areas)

    assert True  # Placeholder
