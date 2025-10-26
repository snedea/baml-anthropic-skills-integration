function AnalyzeDocument(file_content: string, questions: DocumentQuestion[]) -> DocumentAnalysisResult {
    client ClaudeSkills

    prompt #"
        You have access to document processing skills (PDF, DOCX).

        Document content or file reference:
        {{ file_content }}

        Please answer the following questions about the document:
        {% for q in questions %}
        - {{ q.question }}{% if q.context %} (Context: {{ q.context }}){% endif %}
        {% endfor %}

        For each question:
        1. Extract relevant information from the document
        2. Provide a clear, concise answer
        3. Note the page number if applicable
        4. Rate your confidence (0-1)

        Also provide:
        - Overall document summary
        - Key findings that might not be covered by specific questions
        - Any relevant metadata

        Return your analysis in the specified structured format.
    "#
}

function AnalyzeDataset(data_source: string, analysis_type: AnalysisType, focus_areas: string[]) -> DataAnalysisResult {
    client ClaudeSkills

    prompt #"
        You have access to data processing skills for analyzing datasets.

        Data source: {{ data_source }}
        Analysis type: {{ analysis_type }}
        Focus areas: {% for area in focus_areas %}{{ area }}{% if not loop.last %}, {% endif %}{% endfor %}

        Perform a {{ analysis_type }} on the provided dataset, focusing on:
        {% for area in focus_areas %}
        - {{ area }}
        {% endfor %}

        Your analysis should include:
        1. Key insights with supporting data
        2. Statistical findings where relevant
        3. Trends or patterns identified
        4. Confidence scores for each insight (0-1)
        5. Recommendations for visualizations

        Return structured results with insights, summary, and visualization recommendations.
    "#
}

function MultiSkillAgent(task: AgentTask) -> AgentResult {
    client ClaudeSkills

    prompt #"
        You are an intelligent agent with access to multiple skills:
        {% for skill in task.required_skills %}
        - {{ skill.skill_type }}: {{ skill.skill_id }} (version: {{ skill.version }})
        {% endfor %}

        Your task: {{ task.task_description }}
        Maximum iterations: {{ task.max_iterations }}

        Approach this task systematically:
        1. Analyze what needs to be done
        2. Determine which skills are needed and in what order
        3. Invoke skills progressively (only when necessary)
        4. Combine results from multiple skills
        5. Synthesize a final answer

        For each step:
        - Describe the action you're taking
        - Specify which skill you're using (if any)
        - Record the result
        - Decide on the next action

        Continue until the task is complete or max iterations reached.

        Return a structured result showing all steps, skills used, and final output.
    "#
}

function SimplePrompt(user_message: string) -> string {
    client ClaudeStandard

    prompt #"
        {{ user_message }}
    "#
}
