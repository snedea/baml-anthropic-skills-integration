/**
 * Streaming utilities for Skills
 */

import type { StreamingUpdate } from './types';

/**
 * Collect a complete streaming response
 */
export async function collectStreamingResponse(
  stream: AsyncGenerator<StreamingUpdate>
): Promise<{ content: string; containerId?: string }> {
  const contentParts: string[] = [];
  let containerId: string | undefined;

  for await (const update of stream) {
    if (update.type === 'content' && update.content) {
      contentParts.push(update.content);
    } else if (update.type === 'pause' && update.containerId) {
      containerId = update.containerId;
    } else if (update.type === 'error') {
      throw new Error(`Streaming error: ${update.error}`);
    }
  }

  return {
    content: contentParts.join(''),
    containerId
  };
}

/**
 * Stream buffer for accumulating responses
 */
export class StreamBuffer {
  private content: string[] = [];
  private containerId?: string;
  private isComplete = false;
  private error?: string;

  async accumulate(stream: AsyncGenerator<StreamingUpdate>): Promise<StreamBuffer> {
    for await (const update of stream) {
      if (update.type === 'content' && update.content) {
        this.content.push(update.content);
      } else if (update.type === 'pause' && update.containerId) {
        this.containerId = update.containerId;
      } else if (update.type === 'complete') {
        this.isComplete = true;
      } else if (update.type === 'error') {
        this.error = update.error;
        break;
      }
    }

    return this;
  }

  getContent(): string {
    return this.content.join('');
  }

  hasError(): boolean {
    return this.error !== undefined;
  }

  getError(): string | undefined {
    return this.error;
  }

  needsContinuation(): boolean {
    return this.containerId !== undefined && !this.isComplete;
  }

  getContainerId(): string | undefined {
    return this.containerId;
  }
}
