"""Type definitions for Skills wrapper"""

from typing import Optional, Literal
from dataclasses import dataclass


@dataclass
class SkillConfig:
    """Configuration for an Anthropic Skill"""
    skill_type: str  # e.g., "PDF", "XLSX", "DOCX"
    skill_id: str    # Anthropic skill identifier
    version: str = "latest"


@dataclass
class StreamingUpdate:
    """Streaming update from skill invocation"""
    type: Literal["content", "pause", "complete", "error"]
    content: Optional[str] = None
    container_id: Optional[str] = None
    error: Optional[str] = None
