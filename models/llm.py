from langchain_community.llms import Ollama

llm = Ollama(model="tinyllama")


def generate_answer(context, question):

    prompt = f"""
You are an expert Financial AI Assistant.

STRICT RULES:

1. Use ONLY the information provided in the context.
2. Never invent facts.
3. Never estimate values.
4. Copy numbers EXACTLY as written.
5. If multiple values are present, explain the difference.
6. If the answer is not present, reply exactly:

"I couldn't find this information in the uploaded documents."

Context:
-----------------------
{context}
-----------------------

Question:
{question}

Answer:
"""

    return llm.invoke(prompt)