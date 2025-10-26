test SimplePromptTest {
    functions [SimplePrompt]

    args {
        user_message "Say hello in a friendly way"
    }
}

test AnalyzeDocumentStructureTest {
    functions [AnalyzeDocument]

    args {
        file_content "Mock PDF content about Q4 financial results. Revenue: $5M. Profit: $1M. Key stakeholders: John Doe (CEO), Jane Smith (CFO)."
        questions [
            { question: "What was the revenue?", context: "Q4 2024" },
            { question: "What was the profit?", context: null },
            { question: "Who are the key stakeholders?", context: null }
        ]
    }
}

test AnalyzeDatasetStructureTest {
    functions [AnalyzeDataset]

    args {
        data_source "sales_data.csv with monthly sales from Jan-Dec 2024"
        analysis_type TREND_ANALYSIS
        focus_areas ["monthly growth", "seasonal patterns"]
    }
}

test MultiSkillAgentStructureTest {
    functions [MultiSkillAgent]

    args {
        task {
            task_description: "Analyze a sample report and summarize findings"
            required_skills: [
                { skill_type: PDF, skill_id: "pdf", version: "latest" }
            ]
            max_iterations: 3
        }
    }
}
