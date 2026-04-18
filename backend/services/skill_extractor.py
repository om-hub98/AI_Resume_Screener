from services.llm_service import call_llm

def extract_skills(text):
    prompt = f"""
    Extract only technical skills from the text.
    Return comma-separated values.

    Text:
    {text}
    """
    return call_llm(prompt)