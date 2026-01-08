from dotenv import load_dotenv

load_dotenv()

from pprint import pprint

from graph.nodes.create_research_plan_node import create_research_plan


def run_test():
    # Minimal valid state required by create_research_plan
    state = {
        "canonical_query": "Explain attention mechanisms",
        "planner_grounding": {
            "canonical_query": "Explain attention mechanisms",
            "discovered_terms": [
                "attention mechanism",
                "self-attention",
                "query key value",
                "transformer attention",
            ],
            "topic_clusters": [
                "attention fundamentals",
                "self-attention mechanism",
                "attention in transformers",
            ],
        },
        "user_feedback": None,
        "planning_iterations": 0,
    }

    result = create_research_plan(state)

    print("\n--- Research Plan ---")
    pprint(result["plan"])

    print("\n--- Metadata ---")
    print("plan_approved:", result["plan_approved"])
    print("planning_iterations:", result["planning_iterations"])


if __name__ == "__main__":
    run_test()
