# 👋 CognitiveBiasEnv: Handover & Status Report

Welcome! This project is an **OpenEnv** environment designed to train agents to recognize and overcome cognitive biases.

---

### 🧠 Current Project State
The environment structure is based on **Gymnasium** and is ready for expansion.

- [x] **Project Scaffolding**: All directories and initial files created.
- [x] **Manifest**: `openenv.yaml` is configured for deployment.
- [x] **Core Logic**: `env.py` contains the base class with:
  - `reset()`
  - `step()`
  - `set_level()` (Easy/Medium/Hard)

### 🚀 Immediate Next Steps (For Cursor or Future AI Sessions)
1. **Scenario Expansion (`scenarios.py`)**: Move the scenario text to a dedicated file and implement more complex branching logic.
2. **LLM-Based Grader (`grader.py`)**: Implement the +0.4 reasoning logic. This will likely involve sending the agent's explanation to an LLM to check if it's logically sound.
3. **Data Revealed Interface**: Implement the "sequential data reveal" pattern (as discussed in previous onboarding tasks).
4. **Hugging Face Deployment**: Prepare the `Dockerfile` for deployment!

### 💡 Design Context
- **Easy Level**: Bandwagon Effect (Social validation vs. Rational analysis).
- **Medium Level**: Sunk Cost Fallacy (Commitment vs. Opportunity Cost).
- **Hard Level**: Anchoring + Confirmation Bias (Initial anchor vs. Evolving data).

---

### 🛠️ Environment Spec
Run the project using:
```bash
pip install -r requirements.txt
python env.py 
```

**Note to Cursor:**
Please maintain the **Gymnasium** standard for API consistency. The goal is to maximize the "Reasoning Reward" (+0.4) by focusing on logically sound chains of thought from the agent.

---
*Created by Antigravity (Google DeepMind) for Mohith.*
