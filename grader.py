# grader.py
# This will be responsible for calculating the "Reasoning Reward" (+0.4) using an LLM.

def calculate_reasoning_score(agent_explanation: str, correct_bias: str) -> float:
    """
    Placeholder for LLM-as-a-judge scoring.
    Score ranges from 0.0 to 0.4 based on logical consistency.
    """
    # TODO: Implement LLM evaluation call (e.g., using Gemini or OpenAI)
    # Simple heuristic for now: length and presence of key words
    if not agent_explanation or len(agent_explanation) < 10:
        return 0.0
    
    score = 0.2
    # Check if they mention the bias name in their reasoning
    if correct_bias.lower() in agent_explanation.lower():
        score += 0.2
        
    return min(float(score), 0.4)
