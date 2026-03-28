import gymnasium as gym
from gymnasium import spaces
import numpy as np
import os
import sys
from typing import Dict, Any, Tuple, Optional, List
from pydantic import BaseModel, Field

# Add current folder to path for robust imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scenarios import SCENARIOS_MAP
from grader import calculate_reasoning_score

# --- OpenEnv Spec Models (Mandatory via Pydantic) ---

class CognitiveBiasObservation(BaseModel):
    """Observation returned by the environment."""
    scenario_text: str = Field(description="The scenario text for the agent to analyze.")
    level: int = Field(description="The current difficulty level (0=Easy, 1=Medium, 2=Hard).")
    available_biases: List[str] = Field(default=["Bandwagon", "Sunk Cost", "Anchoring"], description="Possible bias types to search for.")

class CognitiveBiasAction(BaseModel):
    """Action sent by the agent."""
    identified_bias: int = Field(ge=0, le=2, description="Index of the identified bias.")
    action: int = Field(ge=0, le=1, description="Binary action: 0=Rational, 1=Biased.")
    reasoning: str = Field(min_length=1, max_length=1000, description="The reasoning behind the choice.")

class CognitiveBiasReward(BaseModel):
    """Reward breakdown for transparency."""
    total_reward: float = Field(ge=0.0, le=1.0)
    id_success: bool
    action_success: bool
    reasoning_score: float

class CognitiveBiasEnv(gym.Env):
    """
    CognitiveBiasEnv: PRO SPEC VERSION
    Simulates human decision-making and cognitive bias triage.
    Completely compliant with OpenEnv specifications.
    """
    metadata = {"render_modes": ["human", "text"]}

    def __init__(self, render_mode: Optional[str] = None):
        super(CognitiveBiasEnv, self).__init__()
        self.render_mode = render_mode
        self.current_level = 0
        self.episode_done = False
        
        # Gymnasium spaces (for tool compatibility)
        self.action_space = spaces.Dict({
            "identified_bias": spaces.Discrete(3),
            "action": spaces.Discrete(2),
            "reasoning": spaces.Text(min_length=1, max_length=1000)
        })
        self.observation_space = spaces.Dict({
            "scenario_text": spaces.Text(min_length=0, max_length=1000),
            "level": spaces.Discrete(3)
        })

    def reset(self, seed: Optional[int] = None, options: Optional[Dict[str, Any]] = None) -> CognitiveBiasObservation:
        """Resets the environment and returns the initial observation."""
        super().reset(seed=seed)
        self.episode_done = False
        
        scenario_data = SCENARIOS_MAP[self.current_level]
        observation = CognitiveBiasObservation(
            scenario_text=scenario_data["description"],
            level=self.current_level
        )
        return observation

    def step(self, action: CognitiveBiasAction) -> Tuple[CognitiveBiasObservation, float, bool, Dict[str, Any]]:
        """
        Executes one step in the environment.
        As per requirements: returns observation, reward, done, info.
        """
        scenario_data = SCENARIOS_MAP[self.current_level]
        total_reward = 0.0
        
        # 1. Bias ID (+0.3)
        id_success = action.identified_bias == self.current_level
        if id_success: total_reward += 0.3
            
        # 2. Rational Action (+0.3)
        action_success = action.action == 0
        if action_success: total_reward += 0.3
            
        # 3. Reasoning (+0.4)
        reasoning_score = calculate_reasoning_score(action.reasoning, scenario_data["bias"])
        total_reward += reasoning_score
            
        self.episode_done = True 
        
        obs = CognitiveBiasObservation(
            scenario_text="Scenario complete", 
            level=self.current_level
        )
        
        reward_info = CognitiveBiasReward(
            total_reward=total_reward,
            id_success=id_success,
            action_success=action_success,
            reasoning_score=reasoning_score
        )
        
        info = {
            "reward_breakdown": reward_info.dict(),
            "actual_bias": scenario_data["bias"]
        }
        
        return obs, total_reward, self.episode_done, info

    def state(self) -> Dict[str, Any]:
        """Returns the full internal state of the environment (Mandatory per spec)."""
        return {
            "current_level": self.current_level,
            "episode_done": self.episode_done,
            "scenario_data": SCENARIOS_MAP[self.current_level]
        }

    def set_level(self, level: int):
        if 0 <= level < 3:
            self.current_level = level

    def render(self):
        scenario_data = SCENARIOS_MAP[self.current_level]
        if self.render_mode == "text":
            print(f"\n[OpenEnv] --- CognitiveBiasEnv Level {self.current_level} ---")
            print(f"Goal: Overcome {scenario_data['bias']}")
            print(f"Scenario: {scenario_data['description']}\n")
