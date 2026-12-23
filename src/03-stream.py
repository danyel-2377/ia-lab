from lib.costs import get_cost, save_costs_to_csv
from dotenv import load_dotenv

import anthropic

MODELS = ["claude-haiku-5-5", "claude-sonnet-5-5"]

load_dotenv()

def model_is_valid(model: str) -> bool:
    """
    Check if the provided model name is valid and available in the MODEL_COSTS dictionary.
    """
    return model in MODELS

def main():
    print("Welcome to the Claude Stream!")

    print("Select a model to use:")
    for model in MODELS:
        print(f"- {model}")
    model_choice = input("Enter the model name: \n").strip()
    
    if not model_is_valid(model_choice):
        print(f"Error: Model '{model_choice}' is not valid. Please choose from the available models \n.")
        return

    print("Put the question you want to ask: ")
    user_question = input("Enter your question: \n").strip()

    client = anthropic.Anthropic()

    with client.messages.stream(model=model_choice, max_tokens=10000, system="You are a python tutor. Answer the user's questions in max 5 lines and finish with a question to know if they understood.", messages=[{"role": "user", "content": user_question}]) as stream:
        for texto in stream.text_stream:
            print(texto, end="", flush=True)

        final_msg = stream.get_final_message()
        cost = get_cost(model_choice, final_msg.usage.input_tokens, final_msg.usage.output_tokens)
        save_costs_to_csv(model_choice, final_msg.usage.input_tokens, final_msg.usage.output_tokens, round(cost, 10))

        print(f"Input tokens: {final_msg.usage.input_tokens}")
        print(f"Output tokens: {final_msg.usage.output_tokens}")
        print(f"Usage cost: ${cost:.6f}")

main()