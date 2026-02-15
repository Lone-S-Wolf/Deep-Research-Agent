from typing import cast, List
import json
from langfuse import observe

from graph_v1.states import GraphState

from graph_v1.infra.llms import get_llm
from graph_v1.infra.tavily import get_tavily_client
from graph_v1.infra.prompts import build_planner_web_grounding_prompt


# Helper function to extract the planner signals
def _extract_planner_signals(
    llm,
    query: str,
    search_snippets: List[str],
) -> tuple[list[str], list[str]]:
    """
    Extract canonical terms and coarse topic clusters using the planner LLM.
    """

    prompt = build_planner_web_grounding_prompt(query, search_snippets)

    try:
        response = llm.chat.completions.create(
            model="gpt-oss-20b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )

        content = response.choices[0].message.content
        parsed = json.loads(content)

        return parsed.get("terms", []), parsed.get("clusters", [])

    except Exception as e:
        print("\n\n\nException occured: ", e, "\n\n\n")
        return [], []


# Node-2
@observe(as_type="generation")
def planner_web_grounding(state: "GraphState") -> "GraphState":
    """
    Planner-time web grounding (via shallow web-search).

    - Uses Tavily via infra
    - Uses planner LLM via infra
    - Freshness-biased
    """

    query = state.get("canonical_query", "")
    if not query:
        state["planner_grounding"] = {
            "canonical_query": "",
            "discovered_terms": [],
            "topic_clusters": [],
        }
        return cast("GraphState", state)

    tavily = get_tavily_client()
    llm = get_llm()

    # Graceful fallback if Tavily is unavailable
    if not tavily:
        state["planner_grounding"] = {
            "canonical_query": query,
            "discovered_terms": [],
            "topic_clusters": [],
        }
        return cast("GraphState", state)

    # Tavily search (shallow, freshness-biased)
    try:
        search_results = tavily.search(
            query=query,
            max_results=7,
            search_depth="basic",
            include_answer=False,
            include_raw_content=False,
            freshness=True,
        )
    except Exception:
        search_results = {}

    snippets: list[str] = []
    for item in search_results.get("results", [])[:7]:
        snippet = item.get("content") or item.get("title")
        if snippet:
            snippets.append(snippet.strip())

    # Extract planner signals via LLM
    if llm and snippets:
        terms, clusters = _extract_planner_signals(llm, query, snippets)
    else:
        terms, clusters = [], []

    state["planner_grounding"] = {
        "canonical_query": query,
        "discovered_terms": terms,
        "topic_clusters": clusters,
    }

    return cast("GraphState", state)
