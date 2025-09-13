from backend.llm_engine import LLMEngine

llm = LLMEngine()

def answer_question(prompt, max_length=200):
    try:
        return llm.generate(prompt, max_length=max_length)
    except Exception as e:
        return f"Error: {e}"
