import os
from anthropic import Anthropic, HUMAN_PROMPT, AI_PROMPT

MODEL = "claude-opus-4.5"

def call_claude(prompt: str, max_tokens: int = 400) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("Не найден ANTHROPIC_API_KEY в окружении.")
    client = Anthropic(api_key=api_key)

    full_prompt = HUMAN_PROMPT + prompt + AI_PROMPT
    resp = client.completions.create(
        model=MODEL,
        prompt=full_prompt,
        max_tokens_to_sample=max_tokens,
    )
    # В разных версиях SDK поле с текстом может называться по-разному
    return resp.get("completion") or resp.get("text") or str(resp)

if __name__ == "__main__":
    import sys
    prompt = " ".join(sys.argv[1:]) or "Привет! Представься и скажи, какую модель используешь."
    print(call_claude(prompt))