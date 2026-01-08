from typing import cast, Dict
import json

from graph.states import GraphState

from graph.infra.llms import get_llm, PLANNER_EVALUATOR_MODEL
from graph.infra.prompts import build_planner_prompt


# Helper functions for the node
def _minimal_fallback_plan(query: str) -> Dict:
    """
    Minimal deterministic fallback if LLM fails.
    """
    topic = query if query else "General overview"

    return {
        "topics": [topic],
        "subtopics": {topic: []},
        "priorities": {topic: 1},
        "rationale": {topic: "Derived directly from the user query."},
    }


# Node-3
def create_research_plan(state: "GraphState") -> "GraphState":
    """
    Create a structured research plan based on planner grounding.

    - Uses planner LLM (best-effort)
    - Strictly grounded
    - Human approval required downstream
    """

    canonical_query = state.get("canonical_query", "")
    grounding = state.get("planner_grounding") or {}
    user_feedback = state.get("user_feedback")

    llm = get_llm()

    plan: Dict

    # -------------------------------
    # LLM-based planning
    # -------------------------------
    if llm:
        prompt = build_planner_prompt(
            canonical_query=canonical_query,
            grounding=grounding,
            user_feedback=user_feedback,
        )

        try:
            response = llm.chat.completions.create(
                model=PLANNER_EVALUATOR_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1500,
            )

            content = response.choices[0].message.content
            parsed = json.loads(content)

            # Minimal structural validation
            if (
                isinstance(parsed, dict)
                and "topics" in parsed
                and "subtopics" in parsed
                and "priorities" in parsed
                and "rationale" in parsed
            ):
                plan = parsed
            else:
                plan = _minimal_fallback_plan(canonical_query)

        except Exception as e:
            print("\n\n\nException occured: ", e, "\n\n\n")
            
            plan = _minimal_fallback_plan(canonical_query)

    # Hard fallback (no LLM)
    else:
        plan = _minimal_fallback_plan(canonical_query)

    state["plan"] = plan
    state["plan_approved"] = False
    state["planning_iterations"] = 1

    return cast("GraphState", state)
