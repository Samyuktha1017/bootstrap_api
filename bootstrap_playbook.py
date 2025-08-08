import yaml
import json
from typing import List, Dict, Any

def match_goal_to_steps(goal: str, capabilities: List[str], fragments: List[Dict[str, Any]]) -> List[str]:
    """
    Select best-fit capabilities to match the goal in a minimal plan.
    """
    goal_keywords = goal.lower().split()
    ranked_steps = []

    for cap in capabilities:
        score = sum(1 for word in goal_keywords if word in cap.lower())
        for frag in fragments:
            if any(word in frag['description'].lower() for word in goal_keywords):
                score += 0.5
        if score > 0:
            ranked_steps.append((cap, score))

    # Sort by relevance
    ranked_steps.sort(key=lambda x: -x[1])
    steps = [cap for cap, _ in ranked_steps[:3]]  # pick top 3 steps
    return steps

def bootstrapPlaybook(goal_spec: str, 
                      capability_set: List[str], 
                      knowledge_fragments: List[Dict[str, Any]], 
                      base_confidence: float = 0.6,
                      bonus_per_step: float = 0.1
                      ) -> (Dict[str, Any], Dict[str, Any]):
    """
    Generate a minimal symbolic playbook given a goal and capabilities.
    """
    steps = match_goal_to_steps(goal_spec, capability_set, knowledge_fragments)
    
    confidence = round(base_confidence + bonus_per_step * len(steps), 2)

    playbook = {
        "goal": goal_spec,
        "steps": steps,
        "confidence": confidence
    }

    trace = {
        "goalMatchedKeywords": goal_spec.lower().split(),
        "stepsSelected": steps,
        "capabilitiesAvailable": capability_set,
        "knowledgeUsed": len(knowledge_fragments)
    }

    return playbook, trace


# def run_bootstrap():
#     with open("input_bootstrap.yaml", 'r') as f:
#         data = yaml.safe_load(f)

#     goal = data.get("GoalSpec", "")
#     capabilities = data.get("CapabilitySet", [])
#     fragments = data.get("KnowledgeFragments", [])

#     playbook, trace = bootstrapPlaybook(goal, capabilities, fragments)

#     with open("output_bootstrap.yaml", 'w') as f:
#         yaml.dump({
#             "Playbook": playbook,
#             "BootstrapTrace": trace
#         }, f, sort_keys=False)

#     with open("bootstrap_trace.json", 'w') as f:
#         json.dump(trace, f, indent=2)

#     print("bootstrapPlaybook complete. Output written to 'output_bootstrap.yaml'")


# if __name__ == "__main__":
#     run_bootstrap()
