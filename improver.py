from templates import PROMPT_TEMPLATE

def improve_prompt(original_prompt, analysis):
    return PROMPT_TEMPLATE.format(
        role="an expert professional",
        task=original_prompt,
        audience="a beginner-level user",
        length="300 words",
        tone="clear and simple"
    )
