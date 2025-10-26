"""
Example: Data Analysis with BAML and Anthropic Skills

This example demonstrates how to analyze datasets (CSV, Excel)
using Agent Skills through the BAML integration.
"""

import asyncio
import os
from skills_wrapper import SkillsClient


async def analyze_sales_data():
    """Example: Analyze sales data with trend analysis"""

    client = SkillsClient()

    # Data source (would be a file ID in real usage)
    data_source = "sales_data.csv with monthly sales from Jan-Dec 2024"

    # Analysis parameters
    analysis_type = "TREND_ANALYSIS"
    focus_areas = [
        "monthly growth rate",
        "seasonal patterns",
        "top-performing products",
        "regional differences"
    ]

    print("Analyzing dataset with Agent Skills...")
    print(f"Analysis Type: {analysis_type}")
    print(f"Focus Areas: {', '.join(focus_areas)}")

    try:
        result = await client.analyze_dataset(
            data_source=data_source,
            analysis_type=analysis_type,
            focus_areas=focus_areas
        )

        print("\n=== Analysis Results ===")
        print(f"Response: {result}")

        # With BAML, you would get structured DataAnalysisResult with:
        # - insights: List of DataInsight objects
        # - summary: Overall summary string
        # - visualizations: Recommended charts

    except Exception as e:
        print(f"Error: {e}")


async def analyze_financial_report():
    """Example: Analyze financial data with comparative analysis"""

    client = SkillsClient()

    data_source = "quarterly_financials.xlsx"
    analysis_type = "COMPARATIVE_ANALYSIS"
    focus_areas = [
        "Q1 vs Q4 revenue",
        "profit margin trends",
        "expense categories"
    ]

    print("\n" + "=" * 50)
    print("Financial Report Analysis")
    print("=" * 50)

    try:
        result = await client.analyze_dataset(
            data_source=data_source,
            analysis_type=analysis_type,
            focus_areas=focus_areas
        )

        print(f"\nResults: {result}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("BAML-Anthropic Skills: Data Analysis Example\n")

    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set your Anthropic API key:")
        print("  export ANTHROPIC_API_KEY='your-key-here'")
        exit(1)

    # Run examples
    print("Example 1: Sales Data Trend Analysis")
    print("=" * 50)
    asyncio.run(analyze_sales_data())

    print("\n\nExample 2: Financial Report Comparative Analysis")
    asyncio.run(analyze_financial_report())
