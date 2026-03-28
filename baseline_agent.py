# baseline_agent.py
import os
import sys
# Add current folder to path for robust imports in dynamic environments
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import gymnasium as gym
from env import CognitiveBiasEnv, CognitiveBiasAction

def test_environment():
    # 1. Initialize environment (Text mode)
    env = CognitiveBiasEnv(render_mode="text")
    
    # 2. Iterate through all 3 levels (Easy, Medium, Hard)
    for level in range(3):
        env.set_level(level)
        observation = env.reset()
        env.render()
        
        print(f"Agent Observation: {observation.scenario_text}")
        
        # 3. Simulate a rational agent action using Pydantic Model
        mock_reasoning = f"I am choosing the rational option because the bias is affecting the initial decision path."
        
        action = CognitiveBiasAction(
            identified_bias=level,
            action=0, # Rational
            reasoning=mock_reasoning
        )
        
        obs, reward, done, info = env.step(action)
        
        reward_breakdown = info["reward_breakdown"]
        print(f"Reward Received: {reward:.2f}/1.00")
        print(f"Details: Identification={reward_breakdown['id_success']}, Action={reward_breakdown['action_success']}, ReasoningScore={reward_breakdown['reasoning_score']}")
        print("-" * 50)

if __name__ == "__main__":
    test_environment()
