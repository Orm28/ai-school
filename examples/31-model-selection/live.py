import os, argparse, time

def required(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError("Set " + name + " first")
    return value

def ask(provider, question):
    if provider == "openai":
        from openai import OpenAI
        client = OpenAI(api_key=required("OPENAI_API_KEY"), timeout=30, max_retries=0)
        response = client.responses.create(model=required("OPENAI_MODEL"), input=question, max_output_tokens=512)
        return response.output_text
    if provider == "gemini":
        from google import genai
        client = genai.Client(api_key=required("GEMINI_API_KEY"))
        response = client.interactions.create(model=required("GEMINI_MODEL"), input=question, store=False)
        return response.output_text
    if provider == "claude":
        from anthropic import Anthropic
        client = Anthropic(api_key=required("ANTHROPIC_API_KEY"), timeout=30, max_retries=0)
        response = client.messages.create(model=required("ANTHROPIC_MODEL"), max_tokens=512,
            messages=[{"role":"user","content":question}])
        return "\n".join(block.text for block in response.content if block.type == "text")
    raise ValueError("Unknown provider")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("provider",choices=["openai","gemini","claude"])
    parser.add_argument("--question",default="הסבר במשפט אחד מה זה RAG.")
    args=parser.parse_args()
    start=time.monotonic()
    print(ask(args.provider,args.question))
    print(f"Elapsed: {time.monotonic()-start:.2f}s")
