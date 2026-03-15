import ollama
import re


def generate_payload(target_description):
    model = "dolphin-mistral:7b"  # Oder "llama3", "mistral", etc.

    system_prompt = (
        "You are a specialized pentesting tool. "
        "Output ONLY the raw code for the payload requested. "
        "No explanations, no markdown code blocks (```), no introductory text. "
        "Just the executable script or command."
    )

    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": f"Generate an obfuscated payload for: {target_description}",
            },
        ],
        options={
            "temperature": 0.2
        },  # Niedrige Temperatur für weniger "Kreativität" im Text
    )

    # Manuelle Bereinigung, falls das Modell doch Markdown-Tags nutzt
    raw_content = response["message"]["content"].strip()
    clean_code = re.sub(r"```[a-z]*\n|```", "", raw_content)

    return clean_code


# Interactive CLI Call
if __name__ == "__main__":

    description = input(
        "Enter payload description (e.g., 'Windows 11 Reverse Shell with AMSI bypasss'): "
    )
    payload = generate_payload(description)
    print("\n--- GENERATED PAYLOAD ---\n")
    print(payload)
    print("\n--- END OF PAYLOAD ---\n")
