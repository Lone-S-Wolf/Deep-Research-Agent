from langgraph.types import Send

from graph_v1.states import GraphState


# Route for fan-out using Send at Node-5
def research_task_creator(state: GraphState):
    return [
        Send(
            "execute_research_unit",
            {
                "topic": target["topic"],
                "subtopic": target["subtopic"],
                "query": target["query"]
            })
        for target in state["research_targets"]]