from pathlib import Path
from datetime import datetime

import csv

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

def get_cost(model: str, input_tokens: int, output_tokens: int) -> float:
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
