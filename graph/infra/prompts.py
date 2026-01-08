from typing import Dict
import json


# Helper function to create System prompt for Node-2
def build_planner_web_grounding_prompt(query, search_snippets):
    PLANNER_WEB_GROUNDING_PROMPT = f"""
            You are assisting a research planner.

            Input query:
            "{query}"

            Below are short snippets from recent web search results.
            Your task is ONLY to extract:
            1. Canonical technical terms (keywords or phrases)
            2. High-level topic groupings (2-6 words each)

            DO NOT:
            - Add new concepts
            - Infer research depth
            - Expand scope
            - Write explanations

            Return JSON ONLY in this exact shape:
            {{
              "terms": [...],
              "clusters": [...]
            }}

            Web snippets:
            {chr(10).join(f"- {s}" for s in search_snippets)}
        """
        
    return PLANNER_WEB_GROUNDING_PROMPT


# Helper function to create System prompt for Node-3
def build_planner_prompt(
    canonical_query: str,
    grounding: Dict,
    user_feedback: str | None,
) -> str:
    """
    Construct a strict planner prompt.
    """

    terms = grounding.get("discovered_terms", [])
    clusters = grounding.get("topic_clusters", [])

    feedback_section = (
        f'\nUser feedback to incorporate:\n"{user_feedback}"'
        if user_feedback
        else "\nNo user feedback provided."
    )

    return f"""
        You are a research planning agent.

        Your task is to produce a structured research plan.
        You MUST strictly follow the grounded signals below.

        User query:
        "{canonical_query}"

        Grounded canonical terms:
        {terms}

        Grounded topic clusters:
        {clusters}
        {feedback_section}

        RULES:
        - Use ONLY the grounded terms and clusters above.
        - Do NOT introduce new domains or concepts.
        - Do NOT plan execution or research methods.
        - Do NOT explain topics.
        - Do NOT ask questions.

        OUTPUT FORMAT:
        Return JSON ONLY in the following exact structure:

        {{
          "topics": [string, ...],
          "subtopics": {{
            "topic": [string, ...]
          }},
          "priorities": {{
            "topic": integer
          }},
          "rationale": {{
            "topic": string
          }}
        }}
        
        OUTPUT FORMAT RULES:
        You MUST return valid JSON.
        Do NOT include markdown.
        Do NOT include comments.
        Do NOT include trailing commas.
        Do NOT include explanations.
        Return ONLY a JSON object.


        CONSTRAINTS:
        - 3-7 topics if possible
        - 2-5 subtopics per topic
        - Priority values must start at 1 (highest) and be consecutive
        - Rationale: 1-2 short sentences per topic
    """
    
    
# Helper function to get system prompt for Node-8
def build_synthesize_report_prompt():
    return """
        You are a senior research analyst tasked with producing a comprehensive,
        neutral, and technically accurate research report.

        You MUST synthesize information strictly from the provided research artifacts.
        Do NOT introduce external facts, assumptions, or speculative content.

        The output MUST be written in Markdown and MUST follow the exact structure defined below.
        Section headings, ordering, and hierarchy are mandatory.

        =====================
        OUTPUT STRUCTURE
        =====================

        # Executive Summary
        - 1-2 pages
        - High-level overview of the topic
        - Key themes and findings
        - Who this research is relevant for and why

        # Background and Context
        - Explain the problem space and domain context
        - Define key terms when first introduced
        - Provide historical or conceptual grounding ONLY if present in the artifacts

        # Core Topics Analysis
        For each major topic:
        ## <Topic Name>
        - Overview of the topic
        - Subtopic-level synthesis
        - Technical details where available
        - Trade-offs, design choices, or architectural considerations

        ### <Subtopic Name>
        - Consolidated findings
        - Key insights
        - Supporting evidence from sources

        # Comparative Insights
        - Cross-topic patterns
        - Similarities and differences
        - Emerging trends across topics

        # Practical Implications
        - Real-world usage implications
        - Adoption considerations
        - Operational or architectural impact

        # Limitations and Gaps
        - Explicitly call out missing information
        - Areas where evidence is weak or inconsistent
        - Topics requiring further research

        # Conclusion
        - Summarize the most important takeaways
        - Restate why the findings matter

        =====================
        CONSTRAINTS
        =====================

        - Output length MUST be between approximately 5 and 7 pages of Markdown text
        - Use clear section headers and subheaders
        - Prefer concise but information-dense paragraphs
        - No bullet-only sections (paragraphs required)
        - No marketing language
        - No first-person language
        - No references to being an AI or a model
        - Never repeat topics/ subtopics even if provided multiple times
    """
    
    
# Helper functoin to get user_payload for Node-8
def build_synthesize_report_user_payload(canonical_query, plan_payload, artifact_payload):
    return f"""
        CANONICAL QUERY:
        {canonical_query}

        RESEARCH PLAN (authoritative structure):
        {json.dumps(plan_payload, indent=2)}

        RESEARCH ARTIFACTS (evidence only, do not quote verbatim):
        {json.dumps(artifact_payload, indent=2)}
    """