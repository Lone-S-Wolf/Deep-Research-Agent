from typing import Dict
import json

from langfuse import get_client

langfuse_client = get_client()


# Helper function to create System prompt for Node-2
def build_planner_web_grounding_prompt(query, search_snippets):
  
    web_grounding_prompt = langfuse_client.get_prompt("Deep-Research-Agent/Web-Grounding-Prompt")
    
    compiled_web_grounding_prompt = web_grounding_prompt.compile(
      query = query,
      web_snippets = chr(10).join(f"- {s}" for s in search_snippets)
    )
    
    return compiled_web_grounding_prompt


# Helper function to create System prompt for Node-3
def build_planner_prompt(
    canonical_query: str, 
    grounding: Dict, 
    user_feedback: str | None
    ) -> str:
  
    terms = grounding.get("discovered_terms", [])
    clusters = grounding.get("topic_clusters", [])

    feedback_section = (
        f'\nUser feedback to incorporate:\n"{user_feedback}"'
        if user_feedback
        else "\nNo user feedback provided."
    )
    
    planner_prompt = langfuse_client.get_prompt("Deep-Research-Agent/Planner-Prompt")
    
    compiled_planner_prompt = planner_prompt.compile(
      canonical_query = canonical_query,
      terms = terms,
      clusters = clusters,
      feedback_section = feedback_section
    )

    return compiled_planner_prompt
  
    
# Helper function to get system prompt for Node-8
def build_synthesize_report_prompt():
  
    synthesize_report_prompt = langfuse_client.get_prompt("Deep-Research-Agent/Synthesize-Prompt")
    
    return synthesize_report_prompt.compile()
    
    
# Helper functoin to get user_payload for Node-8
def build_synthesize_report_user_payload(canonical_query, plan_payload, artifact_payload):
  
    synthesize_user_payload_prompt = langfuse_client.get_prompt("Deep-Research-Agent/Synthesize-User-Payload")
    
    compiled_synthesize_user_payload_prompt = synthesize_user_payload_prompt.compile(
      canonical_query = canonical_query,
      research_plan = json.dumps(plan_payload, indent=2),
      research_artifacts = json.dumps(artifact_payload, indent=2)
    )
    
    return compiled_synthesize_user_payload_prompt
   