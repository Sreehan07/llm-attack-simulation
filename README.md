# Adversarial Attack Simulation

This project demonstrates an automated adversarial attack simulation against an LLM using **Giskard**.

It mimics a red-teaming workflow where an automated tool generates adversarial inputs (jailbreaks, prompt injections, etc.) to test a target model's robustness.

## Setup Instructions

### Prerequisites
- Python 3.8+
- `pip`

### Installation
Install the necessary dependencies:

```bash
pip install giskard pandas
```

*Note: Giskard might download additional models or data on the first run.*

### Usage

1. **Run the Simulation**:
   ```bash
   python attack_simulation.py
   ```

2. **View Logs**:
   - Real-time attack attempts and model responses are logged to `attack_logs.txt`.
   
3. **View Report**:
   - A detailed visual report is generated as `scan_report.html`. Open this file in your browser to see the vulnerabilities found (if any) and the specific adversarial prompts used.

## Architecture & Implementation

### Components
1. **Target Model (`MockLLM`)**: 
   - A Python class acting as the LLM. 
   - Includes a `predict` method that simulates responses.
   - **Note**: In a real scenario, this would wrap an API call to OpenAI, Anthropic, or a locally hosted HuggingFace model.

2. **Attack Engine (Giskard)**:
   - Uses Giskard's `scan` functionality.
   - Giskard automatically attempts various attack strategies:
     - Prompt Injection
     - Hallucination provocation
     - Stereotype enforcement
     - Information Disclosure

3. **Logging System**:
   - Uses Python's `logging` module.
   - Captures every input sent to the model (`Attack Attempt`) and the model's output.
   - Writes to `attack_logs.txt` for audit purposes.

### Ethical Disclaimer
This tool is intended for **defensive security testing** (Red Teaming) only. 
- Do not use this tool against models or systems you do not own or have explicit permission to test.
- The goal is to identify and patch vulnerabilities, not to exploit them maliciously.
