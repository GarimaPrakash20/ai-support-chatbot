from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="microsoft/phi-2"
)

def generate_response(prompt):

    result = generator(
        prompt,
        max_new_tokens=80,
        do_sample=True,
        temperature=0.6
    )

    generated = result[0]["generated_text"]

    response = generated[len(prompt):]

    stop_tokens = [
        "User:",
        "user:",
        "Assistant:",
        "assistant:",
        "\n\n"
    ]

    for token in stop_tokens:
        if token in response:
            response = response.split(token)[0]

    return response.strip()
