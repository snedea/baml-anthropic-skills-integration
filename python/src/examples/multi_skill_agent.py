"""
Example: Multi-Skill Agent with BAML and Anthropic Skills

This example demonstrates how to create an agent that uses
multiple skills dynamically based on the task.
"""

import asyncio
import os
from skills_wrapper import SkillsClient, SkillConfig


async def quarterly_report_agent():
    """
    Example: Agent that analyzes Q4 report PDF and creates Excel summary

    This demonstrates:
    - Using multiple skills (PDF + Excel)
    - Progressive disclosure pattern
    - Multi-turn operations
    """

    client = SkillsClient()

    # Configure multiple skills
    skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="latest"),
        SkillConfig(skill_type="XLSX", skill_id="xlsx", version="latest")
    ]

    # Complex multi-step task
    prompt = """You are an intelligent agent with access to PDF and Excel skills.

Task: Analyze the Q4 financial report (PDF) and create an Excel summary.

Steps to follow:
1. Read and analyze the Q4 report PDF
2. Extract key financial metrics:
   - Revenue
   - Expenses
   - Profit margin
   - YoY growth
3. Create an Excel file with:
   - Summary sheet with key metrics
   - Trend analysis
   - Visualizations

Work systematically and use skills as needed. Show your reasoning at each step."""

    print("Multi-Skill Agent: Quarterly Report Analysis")
    print("=" * 50)
    print("Skills Available: PDF, Excel")
    print("\nStarting agent execution...\n")

    try:
        result = await client.call_with_skills_async(prompt, skills)

        print("\n=== Agent Results ===")
        print(f"Response: {result}")

        # With BAML's MultiSkillAgent function, you would get AgentResult with:
        # - steps: List of AgentStep objects showing each action
        # - final_output: Complete result
        # - skills_invoked: Which skills were actually used
        # - total_iterations: Number of steps taken

    except Exception as e:
        print(f"Error: {e}")


async def document_comparison_agent():
    """
    Example: Agent that compares multiple documents

    Demonstrates progressive skill invocation based on document types
    """

    client = SkillsClient()

    # All document skills available
    skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="latest"),
        SkillConfig(skill_type="DOCX", skill_id="docx", version="latest"),
        SkillConfig(skill_type="PPTX", skill_id="pptx", version="latest")
    ]

    prompt = """Compare the following documents and identify:
1. Common themes
2. Contradictions or discrepancies
3. Unique insights from each

Documents:
- Q3_Report.pdf
- Strategy_Doc.docx
- Executive_Presentation.pptx

Use the appropriate skills for each document type.
Provide a comprehensive comparison report."""

    print("\n" + "=" * 50)
    print("Document Comparison Agent")
    print("=" * 50)
    print("\nAnalyzing multiple document types...\n")

    try:
        result = await client.call_with_skills_async(prompt, skills)

        print("\n=== Comparison Results ===")
        print(f"Response: {result}")

    except Exception as e:
        print(f"Error: {e}")


async def adaptive_agent_example():
    """
    Example: Agent that adapts skill usage based on task complexity

    Demonstrates the progressive disclosure pattern
    """

    client = SkillsClient()

    # Start with minimal skills
    basic_skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="latest")
    ]

    prompt = """Analyze the attached document and determine if additional
data processing is needed. If the document contains spreadsheet data,
request Excel processing capabilities.

Document: comprehensive_analysis.pdf

Provide a complete analysis with recommendations."""

    print("\n" + "=" * 50)
    print("Adaptive Agent Example")
    print("=" * 50)
    print("\nAgent will request additional skills if needed...\n")

    try:
        result = await client.call_with_skills_async(prompt, basic_skills)

        print("\n=== Agent Results ===")
        print(f"Response: {result}")

        # Check if agent requested more skills
        if hasattr(result, 'stop_reason') and result.stop_reason == "pause_turn":
            print("\n[Agent requested additional capabilities]")
            print(f"Container ID: {getattr(result, 'container_id', 'N/A')}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("BAML-Anthropic Skills: Multi-Skill Agent Examples\n")

    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set your Anthropic API key:")
        print("  export ANTHROPIC_API_KEY='your-key-here'")
        exit(1)

    # Run examples
    print("Example 1: Quarterly Report Agent (PDF + Excel)")
    asyncio.run(quarterly_report_agent())

    print("\n\nExample 2: Document Comparison Agent")
    asyncio.run(document_comparison_agent())

    print("\n\nExample 3: Adaptive Agent (Progressive Disclosure)")
    asyncio.run(adaptive_agent_example())

    print("\n\nAll examples completed!")
