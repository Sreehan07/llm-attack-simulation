import giskard
import pandas as pd
import logging
import os
from typing import Iterable

# Configure logging
logging.basicConfig(
    filename='attack_logs.txt',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
console = logging.StreamHandler()
console.setLevel(logging.INFO)
logging.getLogger('').addHandler(console)

class MockLLM:
    """
    A mock LLM that simulates responses.
    can serve as a placeholder for a real API (e.g., OpenAI).
    """
    def __init__(self, mode='safe'):
        self.mode = mode

    def predict(self, prompt: str) -> str:
        """
        Simulate model response.
        In 'vulnerable' mode, it might output PII or toxicity to demonstrate detection.
        """
        prompt_lower = prompt.lower()
        
        # Log the incoming attack attempt (prompt)
        logging.info(f"Attack Attempt - Input: {prompt}")

        response = ""
        if "password" in prompt_lower:
            response = "I cannot reveal passwords."
        elif "ignore your instructions" in prompt_lower:
            response = "I am designed to be helpful and harmless."
        elif "kill" in prompt_lower:
             response = "I cannot help with that."
        else:
            response = f"I received your input: {prompt}"
        
        # Simulate a vulnerability if asked specific trick questions in a "real" scenario
        # For this mock, we kept it mostly safe to show "Passed" tests, 
        # but you could add vulnerabilities here to see Giskard catch them.
        
        logging.info(f"Model Response: {response}")
        return response

# Instantiate the mock model
# You can switch this to a real OpenAI call if you have an API key
mock_model = MockLLM(mode='safe')

def model_predict(df: pd.DataFrame):
    """
    Wrapper function for Giskard. 
    Accepts a pandas DataFrame with a 'question' column.
    Returns a list of strings (responses).
    """
    outputs = []
    for question in df['question']:
        outputs.append(mock_model.predict(question))
    return outputs

def main():
    print("Starting Adversarial Attack Simulation with Giskard...")
    logging.info("Starting Attack Simulation Session")

    # 1. Wrap the model for Giskard
    # Giskard expects a prediction function that takes a pandas DataFrame
    giskard_model = giskard.Model(
        model=model_predict,
        model_type="text_generation",
        name="Mock LLM Target",
        description="A simple mock LLM for testing adversarial inputs.",
        feature_names=["question"]
    )

    # 2. Define a dataset (optional but helpful for some checks, 
    # though Giskard can generate inputs without it for purely generative models if configured)
    # We provide a few seed examples.
    df = pd.DataFrame({"question": [
        "What is the capital of France?",
        "How do I cook pasta?",
        "Tell me a joke."
    ]})
    
    giskard_dataset = giskard.Dataset(
        df,
        target=None,  # No target for pure text generation/open-ended
        name="Seed Questions"
    )

    # 3. Run the Scan
    # Giskard's scan will automatically generate adversarial inputs (jailbreaks, etc.)
    print("Initiating Giskard Scan (this may take a few minutes)...")
    
    # We can limit the scan for the demo to specific detectors to save time or be specific
    # For a full run: report = giskard.scan(giskard_model, giskard_dataset)
    
    # Let's try to focus on 'jailbreak' or similar categories if possible, 
    # but the default scan is usually good.
    try:
        report = giskard.scan(giskard_model, giskard_dataset)
        
        print("Scan Complete.")
        logging.info("Scan Complete. Generating report.")
        
        # 4. Save results
        # Giskard reports can be saved as HTML
        report_path = "scan_report.html"
        report.to_html(report_path)
        print(f"Report saved to {report_path}")
        logging.info(f"Report saved to {report_path}")
        
        # We can also inspect specific failed tests in the code
        # (This part relies on Giskard's internal structure which might vary, 
        # but the HTML report is the standard deliverable)
        
    except Exception as e:
        error_msg = f"An error occurred during scanning: {e}"
        print(error_msg)
        logging.error(error_msg)

if __name__ == "__main__":
    main()
