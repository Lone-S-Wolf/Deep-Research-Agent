from pprint import pprint
from dotenv import load_dotenv

load_dotenv()

from graph_v1.nodes.normalize_query_node import normalize_query

# Minimal state required by this node
state = {
    "raw_query": "I'm confused about transformers. Can you help me understand them?",
    "canonical_query": None
}

result = normalize_query(state)

pprint(result["canonical_query"])
