"""Streaming utilities for Skills"""

from typing import AsyncIterator, Optional
from .types import StreamingUpdate


async def collect_streaming_response(
    stream: AsyncIterator[StreamingUpdate]
) -> tuple[str, Optional[str]]:
    """
    Collect a complete streaming response.

    Args:
        stream: Async iterator of StreamingUpdate objects

    Returns:
        Tuple of (full_content, container_id)
    """
    content_parts = []
    container_id = None

    async for update in stream:
        if update.type == "content" and update.content:
            content_parts.append(update.content)
        elif update.type == "pause" and update.container_id:
            container_id = update.container_id
        elif update.type == "error":
            raise RuntimeError(f"Streaming error: {update.error}")

    return "".join(content_parts), container_id


class StreamBuffer:
    """Buffer for accumulating streaming responses"""

    def __init__(self):
        self.content = []
        self.container_id = None
        self.is_complete = False
        self.error = None

    async def accumulate(self, stream: AsyncIterator[StreamingUpdate]) -> "StreamBuffer":
        """
        Accumulate streaming updates.

        Args:
            stream: Async iterator of StreamingUpdate objects

        Returns:
            Self for chaining
        """
        async for update in stream:
            if update.type == "content" and update.content:
                self.content.append(update.content)
            elif update.type == "pause" and update.container_id:
                self.container_id = update.container_id
            elif update.type == "complete":
                self.is_complete = True
            elif update.type == "error":
                self.error = update.error
                break

        return self

    def get_content(self) -> str:
        """Get accumulated content as a single string"""
        return "".join(self.content)

    def has_error(self) -> bool:
        """Check if an error occurred"""
        return self.error is not None

    def needs_continuation(self) -> bool:
        """Check if stream paused and needs continuation"""
        return self.container_id is not None and not self.is_complete
