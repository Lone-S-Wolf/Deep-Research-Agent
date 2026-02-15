from dotenv import load_dotenv

load_dotenv()

from pprint import pprint

from graph_v1.nodes.create_research_plan_node import create_research_plan


def run_test():
    # Minimal valid state required by create_research_plan
    state = {
        "canonical_query": "Transformers in machine learning",
        "planner_grounding": {
          "canonical_query": "Transformers in machine learning",
          "discovered_terms": [
            "Transformer",
            "self-attention",
            "multi-head attention",
            "attention mechanism",
            "token",
            "word embedding",
            "positional encoding",
            "query",
            "key",
            "value",
            "encoder",
            "decoder",
            "encoder-decoder architecture",
            "sequence-to-sequence",
            "parallel processing",
            "permutation-equivariant",
            "softmax attention",
            "BERT",
            "DALL-E",
            "Stable Diffusion 3",
            "Sora",
            "LSTM",
            "RNN",
            "neural network",
            "duplicated parameters",
            "projection matrices",
            "embedding dimension",
            "token representations",
            "speech recognition",
            "machine translation",
            "protein sequence analysis",
            "training speed",
            "long sequences handling"
          ],
          "topic_clusters": [
            "Attention mechanisms in transformers",
            "Transformer architecture components",
            "Positional information encoding",
            "Token and embedding representations",
            "Encoder-decoder sequence modeling",
            "Applications of transformer models",
            "Training efficiency and parallelization",
            "Comparative models: RNN and LSTM",
            "Mathematical formulation of self-attention",
            "Multi-modal generation models"
          ]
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
