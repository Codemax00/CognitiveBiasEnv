"""
Inference Script for CognitiveBiasEnv
===================================
MANDATORY:
- Uses OpenAI Client for all LLM calls.
- Environment variables: API_BASE_URL, MODEL_NAME, HF_TOKEN.
"""

import os
import re
import textwrap
from typing import List, Optional, Dict
from openai import OpenAI
from env import CognitiveBiasEnv, CognitiveBiasAction

# --- Config from Environment ---
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
API_KEY = os.getenv("HF_TOKEN") or os.getenv("API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/Llama-3.1-70B-Instruct") # Default if not set

# --- Inference Constants ---
MAX_STEPS = 3 # We have 3 levels: Easy, Medium, Hard
TEMPERATURE = 0.2
MAX_TOKENS = 300

SYSTEM_PROMPT = textwrap.dedent(
    """
    You are an agent inside a simulated human mind. 
    Your goal is to identify cognitive biases and choose rational actions.
    
    You must respond in a structured format:
    BIAS: <Index of identified bias: 0=Bandwagon, 1=Sunk Cost, 2=Anchoring>
    ACTION: <0 for Rational, 1 for Biased>
    REASONING: <A clear explanation of why the bias exists and how to overcome it>
    """
).strip()

def parse_model_response(text: str) -> CognitiveBiasAction:
    """
    Extracts the structured fields from the LLM response.
    """
    bias_match = re.search(r"BIAS:\s*(\d+)", text, re.IGNORECASE)
    action_match = re.search(r"ACTION:\s*(\d+)", text, re.IGNORECASE)
    reasoning_match = re.search(r"REASONING:\s*(.*)", text, re.IGNORECASE | re.DOTALL)
    
    return CognitiveBiasAction(
        identified_bias=int(bias_match.group(1)) if bias_match else 0,
        action=int(action_match.group(1)) if action_match else 0,
        reasoning=reasoning_match.group(1).strip() if reasoning_match else "Evaluating the bias scenario rationally."
    )

def main():
    if not API_KEY:
        print("Error: HF_TOKEN (API_KEY) environment variable is not set.")
        return

    client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)
    env = CognitiveBiasEnv(render_mode="text")
    
    print(f"🚀 Starting Inference for CognitiveBiasEnv using model: {MODEL_NAME}")
    
    total_score = 0
    
    for level in range(MAX_STEPS):
        env.set_level(level)
        observation = env.reset()
        
        print(f"\n--- Processing Level {level} ---")
        user_prompt = f"Level: {level}\nScenario: {observation.scenario_text}\nAvailable clickable bias IDs: 0, 1, 2"
        
        try:
            completion = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            response_text = completion.choices[0].message.content or ""
            print(f"Model Response:\n{response_text}")
            
            # Parse and Step
            action_data = parse_model_response(response_text)
            obs, reward, done, info = env.step(action_data)
            
            total_score += reward
            print(f"Level Reward: {reward:+.2f} | Total Score: {total_score:+.2f}")
            
        except Exception as e:
            print(f"Failed to process level {level}: {e}")
            
    print(f"\n✅ All levels completed. Final Environment Score: {total_score:+.2f}/3.00")


if __name__ == "__main__":
    main()
