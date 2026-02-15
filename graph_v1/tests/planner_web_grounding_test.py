from pprint import pprint
from dotenv import load_dotenv

load_dotenv()

from graph_v1.nodes.planner_web_grounding_node import planner_web_grounding

# Minimal valid state for this node
state = {
    "canonical_query": "Explain attention mechanisms"
}

result = planner_web_grounding(state)

pprint(result["planner_grounding"])
