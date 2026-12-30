def choose(task, local_only=False):
    """Educational rules, not benchmark results."""
    if local_only:
        return "local"
    if task in {"classify", "extract", "route"}:
        return "fast"
    if task in {"plan", "debug-complex", "reason"}:
        return "reasoning"
    if task in {"image", "video", "audio"}:
        return "multimodal"
    if task == "embedding":
        return "embedding"
    return "balanced"

def cost(input_tokens, output_tokens, in_per_million, out_per_million):
    return (input_tokens*in_per_million + output_tokens*out_per_million)/1_000_000

def mock_ask(provider, question):
    if provider not in {"openai","gemini","claude","local"}:
        raise ValueError("unknown provider")
    return {"provider":provider,"text":"[MOCK] הספרייה פתוחה ב-09:00","question":question}
