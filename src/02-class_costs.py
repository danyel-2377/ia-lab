from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime

import anthropic
import csv


load_dotenv()

FILENAME = "costs.csv"
WEIGHT = 1000000
MODEL_COSTS = {
    "claude-haiku-5-5": {
        "input": 0.10,
        "output": 0.50
    },
    "claude-sonnet-5-5": {
        "input": 2,
        "output": 10
    },
}

def get_costs(model: str, input_tokens: int, output_tokens: int) -> float:
    """
    Calculate the cost of using a specific model based on input and output tokens.

    Args:
        model (str): The name of the model used.
        input_tokens (int): The number of input tokens.
        output_tokens (int): The number of output tokens.

    Returns:
        float: The total cost in USD.
    """

    if model not in MODEL_COSTS:
        raise ValueError(f"Cost information for model '{model}' is not available.")

    cost_per_token = MODEL_COSTS[model]
    cost_input = (input_tokens / WEIGHT) * cost_per_token["input"]
    cost_output = (output_tokens / WEIGHT) * cost_per_token["output"]
    total_cost = cost_input + cost_output

    return total_cost

def model_is_valid(model: str) -> bool:
    """
    Check if the provided model name is valid and available in the MODEL_COSTS dictionary.
    """
    return model in MODEL_COSTS

def save_costs_to_csv(model: str, input_tokens: int, output_tokens: int, cost: float):
    """
    Save the cost information to a CSV file.

    Args:
        model (str): The name of the model used.
        input_tokens (int): The number of input tokens.
        output_tokens (int): The number of output tokens.
        cost (float): The total cost in USD.
    """

    if not Path(FILENAME).exists():
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Model", "Input Tokens", "Output Tokens", "Cost (USD)"])

    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), model, input_tokens, output_tokens, cost])

def main():
    """
    Main function to demonstrate the usage of the get_costs function with a sample API call.
    """

    print("Calculating costs for a sample API call...")

    print("Select a model to use:")
    for model in MODEL_COSTS:
        print(f"- {model}")
    model_choice = input("Enter the model name: ").strip()

    if not model_is_valid(model_choice):
        print(f"Error: Model '{model_choice}' is not valid. Please choose from the available models.")
        return

    print("Put the question you want to ask the model in quotes (e.g., \"What is the capital of France?\"):")
    user_question = input("Enter your question: ").strip()

    client = anthropic.Anthropic()

    response = client.messages.create(
        model=model_choice,
        max_tokens=10000,
        messages=[
            {"role": "user", "content": user_question}
        ]
    )

    text = "".join(b.text for b in response.content if b.type == "text")

    print(f"Response from model '{model_choice}':")
    print(text)

    cost = get_costs(model_choice, response.usage.input_tokens, response.usage.output_tokens)
    print(f"Input tokens: {response.usage.input_tokens}")
    print(f"Output tokens: {response.usage.output_tokens}")
    print(f"Usage cost: ${cost:.6f}")
    
    save_costs_to_csv(model_choice, response.usage.input_tokens, response.usage.output_tokens, round(cost, 10))

if __name__ == "__main__":
    main()
