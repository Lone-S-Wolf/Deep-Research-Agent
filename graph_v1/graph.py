from langgraph.graph import StateGraph, START, END

from graph_v1.states import GraphState

from graph_v1.nodes.normalize_query_node import normalize_query
from graph_v1.nodes.planner_web_grounding_node import planner_web_grounding
from graph_v1.nodes.create_research_plan_node import create_research_plan
from graph_v1.nodes.human_plan_review_node import human_review_plan
from graph_v1.nodes.build_research_targets_node import build_research_targets
from graph_v1.nodes.execute_research_node import execute_research_unit
from graph_v1.nodes.finalize_research_node import finalize_research_execution
from graph_v1.nodes.synthesize_report_node import synthesize_research

from graph_v1.routes.research_task_creator_route import research_task_creator
from graph_v1.routes.human_plan_review_route import route_after_plan_review


# Graph builder function for assembling the graph
def build_graph():
    builder = StateGraph(GraphState)

    # Declaration of nodes
    builder.add_node("normalize_query", normalize_query)
    builder.add_node("planner_web_grounding", planner_web_grounding)
    builder.add_node("create_research_plan", create_research_plan)
    builder.add_node("human_review_plan", human_review_plan)
    builder.add_node("build_research_targets", build_research_targets)
    builder.add_node("execute_research_unit", execute_research_unit)
    builder.add_node("finalize_research_execution", finalize_research_execution)
    builder.add_node("synthesize_research", synthesize_research)

    # Declaration of edges
    builder.add_edge(START, "normalize_query")

    builder.add_edge("normalize_query", "planner_web_grounding")
    builder.add_edge("planner_web_grounding", "create_research_plan")
    builder.add_edge("create_research_plan", "human_review_plan")

    # Conditional routing after human review
    builder.add_conditional_edges(
        "human_review_plan",
        route_after_plan_review,
        {
            "create_research_plan": "create_research_plan",
            "research_execution": "build_research_targets",
        },
    )
    
    # Initialize research targets and get ready for fan-out
    builder.add_conditional_edges(
        "build_research_targets", 
        research_task_creator, 
        ["execute_research_unit"]
    )
    
    # Aggregate individual execute_research_unit node outputs
    builder.add_edge("execute_research_unit", "finalize_research_execution")
    
    # Finalize the report on the analysis
    builder.add_edge("finalize_research_execution", "synthesize_research")
    builder.add_edge("synthesize_research", END)

    return builder.compile()
