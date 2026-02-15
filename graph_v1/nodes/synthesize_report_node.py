from typing import cast, List, Dict
from langfuse import observe

from graph_v1.states import GraphState, ResearchArtifact

from graph_v1.infra.llms import get_llm, SYNTHESIS_MODEL
from graph_v1.infra.prompts import build_synthesize_report_prompt, build_synthesize_report_user_payload


# Node-8
@observe(as_type="generation")
def synthesize_research(state: GraphState) -> GraphState:
    """
    Single-pass research synthesis.
    Produces a long-form Markdown report grounded in the research plan and artifacts.
    """

    SYSTEM_PROMPT = build_synthesize_report_prompt()
    
    llm = get_llm()
    if not llm:
        state["final_report"] = None
        return cast(GraphState, state)

    canonical_query = state.get("canonical_query")
    plan = state.get("plan")
    artifacts: List[ResearchArtifact] = state.get("research_artifacts", [])

    if not canonical_query or not plan or not artifacts:
        state["final_report"] = None
        return cast(GraphState, state)

    # Structured inputs for the model
    plan_payload = {
        "topics": plan.get("topics", []),
        "subtopics": plan.get("subtopics", {}),
        "priorities": plan.get("priorities", {}),
        "rationale": plan.get("rationale", {}),
    }

    artifact_payload: List[Dict] = [
        {
            "topic": a["topic"],
            "subtopic": a["subtopic"],
            "sources": a.get("sources", []),
            "snippets": a.get("raw_snippets", []),
        }
        for a in artifacts
        if a.get("raw_snippets")
    ]

    USER_PAYLOAD = build_synthesize_report_user_payload(canonical_query, plan_payload, artifact_payload)

    try:
        response = llm.chat.completions.create(
            model=SYNTHESIS_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": USER_PAYLOAD},
            ],
            temperature=0.2,
            max_tokens=3000,
        )

        final_report = response.choices[0].message.content

    except Exception:
        final_report = None

    state["final_report"] = final_report
    return cast(GraphState, state)
