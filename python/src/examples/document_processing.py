"""
Example: Document Processing with BAML and Anthropic Skills

This example demonstrates how to analyze PDF/DOCX documents
using Agent Skills through the BAML integration.
"""

import asyncio
import os
from typing import List, Dict
from skills_wrapper import SkillsClient, SkillConfig


async def analyze_pdf_example():
    """Example: Analyze a PDF document with specific questions"""

    # Initialize client
    client = SkillsClient()

    # In a real scenario, you would upload a file via Anthropic's Files API
    # and use the file_id here. For this example, we'll use a mock reference.
    file_content = "file_id_from_anthropic_files_api_or_inline_content"

    # Define questions to ask about the document
    questions = [
        {
            "question": "What is the main topic of this document?",
            "context": None
        },
        {
            "question": "What is the total budget mentioned?",
            "context": "Financial section"
        },
        {
            "question": "Who are the key stakeholders?",
            "context": None
        }
    ]

    print("Analyzing document with Agent Skills...")
    print(f"Questions: {len(questions)}")

    try:
        # Call the document analysis
        result = await client.analyze_document(
            file_content=file_content,
            questions=questions
        )

        print("\n=== Analysis Results ===")
        print(f"Response: {result}")

        # In a real implementation with BAML, you would get structured output
        # matching the DocumentAnalysisResult type

    except Exception as e:
        print(f"Error: {e}")


async def analyze_with_streaming():
    """Example: Stream document analysis results"""

    client = SkillsClient()

    # Configure skills
    skills = [
        SkillConfig(skill_type="PDF", skill_id="pdf", version="latest")
    ]

    prompt = """Analyze the attached document and provide:
    1. A comprehensive summary
    2. Key findings
    3. Important dates and numbers

    Be thorough and provide confidence scores."""

    print("Streaming document analysis...")

    try:
        async for update in client.stream_with_skills(prompt, skills):
            if update.type == "content":
                print(update.content, end="", flush=True)
            elif update.type == "pause":
                print(f"\n[Paused - Container ID: {update.container_id}]")
            elif update.type == "complete":
                print("\n[Complete]")
            elif update.type == "error":
                print(f"\n[Error: {update.error}]")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("BAML-Anthropic Skills: Document Processing Example\n")

    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set your Anthropic API key:")
        print("  export ANTHROPIC_API_KEY='your-key-here'")
        exit(1)

    # Run examples
    print("Example 1: Document Analysis")
    print("=" * 50)
    asyncio.run(analyze_pdf_example())

    print("\n\nExample 2: Streaming Analysis")
    print("=" * 50)
    asyncio.run(analyze_with_streaming())
