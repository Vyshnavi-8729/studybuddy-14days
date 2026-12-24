from studybuddy1.llm import get_llm

llm = get_llm()

prompt = """
Classify the sentiment as Positive or Negative.

Example 1:
Text: I love programming.
Sentiment: Positive

Example 2:
Text: I hate waiting.
Sentiment: Negative

Now classify:
Text: I enjoy learning AI.
Sentiment:
"""

response = llm.invoke(prompt)

print(response.content)