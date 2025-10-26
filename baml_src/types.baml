// Skill-related types
enum SkillType {
    XLSX
    DOCX
    PPTX
    PDF
    CUSTOM
}

enum FileType {
    EXCEL
    PDF
    DOCX
    PPTX
    CSV
    JSON
}

enum ExecutionStatus {
    PENDING
    IN_PROGRESS
    COMPLETED
    FAILED
}

// File-based skill result
class FileSkillResult {
    file_id string @description("Files API identifier for download")
    file_type FileType @description("Type of generated file")
    file_name string @description("Original or generated filename")
    summary string @description("LLM-generated summary of contents")
    metadata map<string, string> @description("Additional file metadata")
}

// Data-based skill result
class DataSkillResult {
    structured_data string @description("Parsed structured data as JSON string")
    summary string @description("Analysis summary")
    insights string[] @description("Key insights extracted")
    confidence float @description("Confidence score 0-1")
}

// Document analysis types
class DocumentQuestion {
    question string
    context string? @description("Additional context for the question")
}

class DocumentAnswer {
    question string
    answer string
    page_number int? @description("Source page if applicable")
    confidence float @description("Answer confidence 0-1")
}

class DocumentAnalysisResult {
    answers DocumentAnswer[]
    summary string
    key_findings string[]
    file_metadata map<string, string>
}

// Data analysis types
enum AnalysisType {
    TREND_ANALYSIS
    STATISTICAL_SUMMARY
    COMPARATIVE_ANALYSIS
    PREDICTIVE_INSIGHTS
}

class DataInsight {
    insight string
    supporting_data string @description("Supporting data as JSON string")
    confidence float
}

class DataAnalysisResult {
    analysis_type AnalysisType
    insights DataInsight[]
    summary string
    visualizations string[] @description("Descriptions of recommended charts")
}

// Multi-skill agent types
class SkillConfig {
    skill_type SkillType
    skill_id string
    version string
}

class AgentTask {
    task_description string
    required_skills SkillConfig[]
    max_iterations int
}

class AgentStep {
    step_number int
    action string
    skill_used SkillType?
    result string
    next_action string?
}

class AgentResult {
    task_summary string
    steps AgentStep[]
    final_output string
    skills_invoked SkillType[]
    total_iterations int
}
