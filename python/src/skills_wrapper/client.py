"""SkillsClient: Wrapper around BAML client that injects Skills configuration"""

import os
from typing import List, Dict, Any, Optional, AsyncIterator
from anthropic import Anthropic, AsyncAnthropic
from .types import SkillConfig, StreamingUpdate

# Note: BAML client would be imported here in a real implementation
# from ..baml_client import b


class SkillsClient:
    """
    Wrapper around BAML client that injects Skills configuration via extra_body.

    This client handles:
    - Injecting container configuration for Agent Skills
    - Managing streaming responses with pause_turn handling
    - Container ID caching for multi-turn operations
    - Type-safe skill invocation
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        default_model: str = "claude-sonnet-4-20250514"
    ):
        """
        Initialize SkillsClient.

        Args:
            api_key: Anthropic API key (defaults to ANTHROPIC_API_KEY env var)
            default_model: Model to use for Skills-enabled requests
        """
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        self.client = Anthropic(api_key=self.api_key)
        self.async_client = AsyncAnthropic(api_key=self.api_key)
        self.default_model = default_model
        self.container_cache: Dict[str, str] = {}  # Task ID -> Container ID

    def _build_skills_extra_body(self, skills: List[SkillConfig]) -> Dict[str, Any]:
        """
        Build the extra_body parameter for Skills API.

        Args:
            skills: List of skill configurations

        Returns:
            Dictionary to pass as extra_body parameter
        """
        return {
            "container": {
                "skills": [
                    {
                        "type": "anthropic",
                        "skill_id": skill.skill_id,
                        "version": skill.version
                    }
                    for skill in skills
                ]
            }
        }

    def call_with_skills(
        self,
        prompt: str,
        skills: List[SkillConfig],
        **kwargs
    ) -> Any:
        """
        Call Anthropic API with Skills injection (synchronous).

        Args:
            prompt: The prompt text
            skills: List of skills to enable
            **kwargs: Additional parameters for messages.create

        Returns:
            Anthropic response
        """
        response = self.client.messages.create(
            model=self.default_model,
            max_tokens=kwargs.get("max_tokens", 8192),
            betas=[
                "code-execution-2025-08-25",
                "skills-2025-10-02",
                "files-api-2025-04-14"
            ],
            extra_body=self._build_skills_extra_body(skills),
            messages=[{"role": "user", "content": prompt}]
        )

        # Cache container ID if provided
        if hasattr(response, 'container_id') and response.container_id:
            task_id = kwargs.get('task_id', 'default')
            self.container_cache[task_id] = response.container_id

        return response

    async def call_with_skills_async(
        self,
        prompt: str,
        skills: List[SkillConfig],
        **kwargs
    ) -> Any:
        """
        Call Anthropic API with Skills injection (asynchronous).

        Args:
            prompt: The prompt text
            skills: List of skills to enable
            **kwargs: Additional parameters for messages.create

        Returns:
            Anthropic response
        """
        response = await self.async_client.messages.create(
            model=self.default_model,
            max_tokens=kwargs.get("max_tokens", 8192),
            betas=[
                "code-execution-2025-08-25",
                "skills-2025-10-02",
                "files-api-2025-04-14"
            ],
            extra_body=self._build_skills_extra_body(skills),
            messages=[{"role": "user", "content": prompt}]
        )

        # Cache container ID if provided
        if hasattr(response, 'container_id') and response.container_id:
            task_id = kwargs.get('task_id', 'default')
            self.container_cache[task_id] = response.container_id

        return response

    async def stream_with_skills(
        self,
        prompt: str,
        skills: List[SkillConfig],
        **kwargs
    ) -> AsyncIterator[StreamingUpdate]:
        """
        Stream responses with Skills support.

        Handles pause_turn events for skill execution.

        Args:
            prompt: The prompt text
            skills: List of skills to enable
            **kwargs: Additional parameters for messages.stream

        Yields:
            StreamingUpdate objects
        """
        try:
            async with self.async_client.messages.stream(
                model=self.default_model,
                max_tokens=kwargs.get("max_tokens", 8192),
                betas=[
                    "code-execution-2025-08-25",
                    "skills-2025-10-02",
                    "files-api-2025-04-14"
                ],
                extra_body=self._build_skills_extra_body(skills),
                messages=[{"role": "user", "content": prompt}]
            ) as stream:
                async for event in stream:
                    if event.type == "content_block_delta":
                        text = getattr(event.delta, 'text', '')
                        if text:
                            yield StreamingUpdate(
                                type="content",
                                content=text
                            )
                    elif event.type == "message_stop":
                        final_message = await stream.get_final_message()
                        if final_message.stop_reason == "pause_turn":
                            yield StreamingUpdate(
                                type="pause",
                                container_id=getattr(final_message, 'container_id', None)
                            )
                        else:
                            yield StreamingUpdate(type="complete")
        except Exception as e:
            yield StreamingUpdate(
                type="error",
                error=str(e)
            )

    # Convenience methods for common operations

    async def analyze_document(
        self,
        file_content: str,
        questions: List[Dict[str, Any]]
    ) -> Any:
        """
        Analyze a document using PDF/DOCX skills.

        Args:
            file_content: Document content or file ID
            questions: List of questions to answer

        Returns:
            Structured analysis results
        """
        skills = [
            SkillConfig(skill_type="PDF", skill_id="pdf", version="latest"),
            SkillConfig(skill_type="DOCX", skill_id="docx", version="latest")
        ]

        prompt = f"""Analyze the document and answer these questions:

Document: {file_content}

Questions:
{chr(10).join(f"- {q.get('question')}" for q in questions)}

Provide structured answers with confidence scores."""

        return await self.call_with_skills_async(prompt, skills)

    async def analyze_dataset(
        self,
        data_source: str,
        analysis_type: str,
        focus_areas: List[str]
    ) -> Any:
        """
        Analyze a dataset using data processing skills.

        Args:
            data_source: Data source reference
            analysis_type: Type of analysis to perform
            focus_areas: Areas to focus on

        Returns:
            Structured analysis results
        """
        skills = [
            SkillConfig(skill_type="XLSX", skill_id="xlsx", version="latest")
        ]

        prompt = f"""Analyze this dataset:

Data Source: {data_source}
Analysis Type: {analysis_type}
Focus Areas: {', '.join(focus_areas)}

Provide insights with confidence scores and visualization recommendations."""

        return await self.call_with_skills_async(prompt, skills)
