def analyze_prompt(prompt):
    prompt = prompt.lower()

    return {
        "role_defined": any(word in prompt for word in ["act as", "you are", "assume"]),
        "clear_task": len(prompt.split()) > 3,
        "context_provided": any(word in prompt for word in ["student", "beginner", "professional"]),
        "constraints": any(word in prompt for word in ["limit", "under", "maximum", "words"]),
        "output_format": any(word in prompt for word in ["steps", "bullet", "format"])
    }
