from graph_v1.nodes.finalize_research_node import finalize_research_execution
from graph_v1.states import GraphState


# Simulating no error
def test_finalize_research_execution_no_gaps():
    state: GraphState = {
        "plan": {
            "topics": ["Topic A"],
            "subtopics": {
                "Topic A": ["Sub1", "Sub2"]
            },
            "priorities": {"Topic A": 1},
            "rationale": {"Topic A": "Test topic"},
        },
        "research_artifacts": [
            {
                "topic": "Topic A",
                "subtopic": "Sub1",
                "query_used": "query 1",
                "sources": ["url1"],
                "raw_snippets": ["snippet 1"],
                "notes": None,
            },
            {
                "topic": "Topic A",
                "subtopic": "Sub2",
                "query_used": "query 2",
                "sources": ["url2"],
                "raw_snippets": ["snippet 2"],
                "notes": None,
            },
        ],
        "research_iterations": 0
    }

    result = finalize_research_execution(state)

    assert result["coverage_gaps_found"] is False
    assert result["research_iterations"] == 1

    print("test_finalize_research_execution_no_gaps passed")


# Simulating error
def test_finalize_research_execution_with_gaps():
    state: GraphState = {
        "plan": {
            "topics": ["Topic A", "Topic B"],
            "subtopics": {
                "Topic A": ["Sub1", "Sub2"],
                "Topic B": ["Sub3"]
            },
            "priorities": {"Topic A": 1, "Topic B": 2},
            "rationale": {"Topic A": "Test topic", "Topic B": "Another test topic"},
        },
        "research_artifacts": [
            {
                "topic": "Topic A",
                "subtopic": "Sub1",
                "query_used": "query 1",
                "sources": ["url1"],
                "raw_snippets": ["snippet 1"],
                "notes": None,
            },
            {
                "topic": "Topic A",
                "subtopic": "Sub2",
                "query_used": "query 2",
                "sources": ["url2"],
                "raw_snippets": ["snippet 2"],
                "notes": None,
            },
        ],
        "research_iterations": 0
    }

    result = finalize_research_execution(state)

    assert result["coverage_gaps_found"] is True

    assert result["research_iterations"] == 1

    print("test_finalize_research_execution_with_gaps passed")


if __name__ == "__main__":
    test_finalize_research_execution_no_gaps()
    test_finalize_research_execution_with_gaps()
