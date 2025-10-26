/**
 * SkillsClient: Wrapper around BAML client that injects Skills configuration
 */

import Anthropic from '@anthropic-ai/sdk';
import type { SkillConfig, StreamingUpdate, DocumentQuestion, DocumentAnalysisResult, DataAnalysisResult } from './types';

export class SkillsClient {
  private client: Anthropic;
  private defaultModel: string;
  private containerCache: Map<string, string>;

  constructor(
    apiKey?: string,
    defaultModel: string = 'claude-sonnet-4-20250514'
  ) {
    this.client = new Anthropic({ apiKey });
    this.defaultModel = defaultModel;
    this.containerCache = new Map();
  }

  /**
   * Build extra_body parameter for Skills API
   */
  private buildSkillsExtraBody(skills: SkillConfig[]): any {
    return {
      container: {
        skills: skills.map(skill => ({
          type: 'anthropic',
          skill_id: skill.skillId,
          version: skill.version || 'latest'
        }))
      }
    };
  }

  /**
   * Call Anthropic API with Skills injection
   */
  async callWithSkills(
    prompt: string,
    skills: SkillConfig[],
    options: { maxTokens?: number; taskId?: string } = {}
  ): Promise<any> {
    const response = await this.client.messages.create({
      model: this.defaultModel,
      max_tokens: options.maxTokens || 8192,
      betas: [
        'code-execution-2025-08-25',
        'skills-2025-10-02',
        'files-api-2025-04-14'
      ] as any,
      extra_body: this.buildSkillsExtraBody(skills) as any,
      messages: [{ role: 'user', content: prompt }]
    });

    // Cache container ID if provided
    if ((response as any).container_id) {
      const taskId = options.taskId || 'default';
      this.containerCache.set(taskId, (response as any).container_id);
    }

    return response;
  }

  /**
   * Stream responses with Skills support
   */
  async* streamWithSkills(
    prompt: string,
    skills: SkillConfig[],
    options: { maxTokens?: number } = {}
  ): AsyncGenerator<StreamingUpdate> {
    try {
      const stream = await this.client.messages.stream({
        model: this.defaultModel,
        max_tokens: options.maxTokens || 8192,
        betas: [
          'code-execution-2025-08-25',
          'skills-2025-10-02',
          'files-api-2025-04-14'
        ] as any,
        extra_body: this.buildSkillsExtraBody(skills) as any,
        messages: [{ role: 'user', content: prompt }]
      });

      for await (const event of stream) {
        if (event.type === 'content_block_delta') {
          const text = (event.delta as any).text || '';
          if (text) {
            yield { type: 'content', content: text };
          }
        } else if (event.type === 'message_stop') {
          const finalMessage = await stream.finalMessage();
          if (finalMessage.stop_reason === 'pause_turn') {
            yield {
              type: 'pause',
              containerId: (finalMessage as any).container_id
            };
          } else {
            yield { type: 'complete' };
          }
        }
      }
    } catch (error) {
      yield {
        type: 'error',
        error: error instanceof Error ? error.message : 'Unknown error'
      };
    }
  }

  /**
   * Analyze a document using PDF/DOCX skills
   */
  async analyzeDocument(
    fileContent: string,
    questions: DocumentQuestion[]
  ): Promise<any> {
    const skills: SkillConfig[] = [
      { skillType: 'PDF', skillId: 'pdf', version: 'latest' },
      { skillType: 'DOCX', skillId: 'docx', version: 'latest' }
    ];

    const prompt = `Analyze the document and answer these questions:

Document: ${fileContent}

Questions:
${questions.map(q => `- ${q.question}${q.context ? ` (Context: ${q.context})` : ''}`).join('\n')}

Provide structured answers with confidence scores.`;

    return this.callWithSkills(prompt, skills);
  }

  /**
   * Analyze a dataset using data processing skills
   */
  async analyzeDataset(
    dataSource: string,
    analysisType: string,
    focusAreas: string[]
  ): Promise<any> {
    const skills: SkillConfig[] = [
      { skillType: 'XLSX', skillId: 'xlsx', version: 'latest' }
    ];

    const prompt = `Analyze this dataset:

Data Source: ${dataSource}
Analysis Type: ${analysisType}
Focus Areas: ${focusAreas.join(', ')}

Provide insights with confidence scores and visualization recommendations.`;

    return this.callWithSkills(prompt, skills);
  }

  /**
   * Get cached container ID for a task
   */
  getContainerId(taskId: string = 'default'): string | undefined {
    return this.containerCache.get(taskId);
  }

  /**
   * Clear container cache
   */
  clearContainerCache(): void {
    this.containerCache.clear();
  }
}
