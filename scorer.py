def score_prompt(analysis):
    score = 0
    feedback = []

    # Task clarity (always some score)
    if analysis["clear_task"]:
        score += 20
    else:
        score += 5
        feedback.append("Prompt is too short or unclear.")

    # Role
    if analysis["role_defined"]:
        score += 20
    else:
        feedback.append("No role specified (e.g., Act as a teacher).")

    # Context
    if analysis["context_provided"]:
        score += 20
    else:
        feedback.append("No target audience or context mentioned.")

    # Constraints
    if analysis["constraints"]:
        score += 20
    else:
        feedback.append("No constraints like length or tone provided.")

    # Output format
    if analysis["output_format"]:
        score += 20
    else:
        feedback.append("No output format specified (steps, bullets, etc.).")

    return score, feedback
