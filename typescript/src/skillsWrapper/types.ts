/**
 * Type definitions for Skills wrapper
 */

export interface SkillConfig {
  skillType: string;  // e.g., "PDF", "XLSX", "DOCX"
  skillId: string;    // Anthropic skill identifier
  version?: string;   // Skill version (defaults to "latest")
}

export type StreamingUpdateType = 'content' | 'pause' | 'complete' | 'error';

export interface StreamingUpdate {
  type: StreamingUpdateType;
  content?: string;
  containerId?: string;
  error?: string;
}

export interface DocumentQuestion {
  question: string;
  context?: string;
}

export interface DocumentAnalysisResult {
  answers: Array<{
    question: string;
    answer: string;
    pageNumber?: number;
    confidence: number;
  }>;
  summary: string;
  keyFindings: string[];
  fileMetadata: Record<string, string>;
}

export interface DataAnalysisResult {
  analysisType: string;
  insights: Array<{
    insight: string;
    supportingData: string;
    confidence: number;
  }>;
  summary: string;
  visualizations: string[];
}

export interface AgentResult {
  taskSummary: string;
  steps: Array<{
    stepNumber: number;
    action: string;
    skillUsed?: string;
    result: string;
    nextAction?: string;
  }>;
  finalOutput: string;
  skillsInvoked: string[];
  totalIterations: number;
}
