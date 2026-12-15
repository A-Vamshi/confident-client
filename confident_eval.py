ANSWERS = {
    "What is the capital of France?": "The capital of France is Paris.",
    "How many legs does a spider have?": "A spider has eight legs.",
    "What is the boiling point of water at sea level?": "Water boils at 100 °C (212 °F) at sea level.",
}

FALLBACK_ANSWER = "I'm not sure."


def run(input):
    return ANSWERS.get(input, FALLBACK_ANSWER)
