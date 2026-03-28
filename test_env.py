# test_env.py
import os
import sys
# Add current folder to path for robust imports in dynamic environments
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pytest
from env import CognitiveBiasEnv

def test_easy_level_success():
    env = CognitiveBiasEnv()
    env.set_level(0) # Easy: Bandwagon
    obs, info = env.reset()
    
    action = {
        "identified_bias": 0,
        "action": 0,
        "reasoning": "Bandwagon effect occurs when people do something primarily because others are doing it."
    }
    
    _, reward, terminated, truncated, info = env.step(action)
    
    # +0.3 (ID) + 0.3 (Action) + 0.4 (Reasoning) = 1.00
    assert reward == 1.00
    assert info["id_success"] is True
    assert info["action_success"] is True
    assert info["reasoning_score"] == 0.4

def test_medium_level_failure():
    env = CognitiveBiasEnv()
    env.set_level(1) # Medium: Sunk Cost
    obs, info = env.reset()
    
    # Biased action, wrong ID
    action = {
        "identified_bias": 0, # Wrong bias
        "action": 1,          # Biased action
        "reasoning": "Short" # Poor reasoning
    }
    
    _, reward, terminated, truncated, info = env.step(action)
    
    # 0.0 + 0.0 + 0.1 = 0.10
    assert reward <= 0.2
    assert info["id_success"] is False
    assert info["action_success"] is False
    assert info["reasoning_score"] < 0.4

if __name__ == "__main__":
    pytest.main([__file__])
