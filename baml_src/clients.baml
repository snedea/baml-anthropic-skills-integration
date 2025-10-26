// Standard Claude client (no skills)
client<llm> ClaudeStandard {
    provider anthropic
    options {
        model claude-sonnet-4-20250514
        api_key env.ANTHROPIC_API_KEY
        max_tokens 4096
    }
}

// Skills-enabled Claude client
// Note: Skills configuration injected at runtime via extra_body
client<llm> ClaudeSkills {
    provider anthropic
    options {
        model claude-sonnet-4-20250514
        api_key env.ANTHROPIC_API_KEY
        max_tokens 8192
        // Beta headers and container config added by wrapper layer
    }
}

// Cost-optimized client for lighter workloads
client<llm> ClaudeHaiku {
    provider anthropic
    options {
        model claude-3-5-haiku-20241022
        api_key env.ANTHROPIC_API_KEY
        max_tokens 2048
    }
}
