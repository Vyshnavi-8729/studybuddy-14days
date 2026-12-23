# Day 03 – Model Comparison
## Models Tested
1. Large Groq – `openai/gpt-oss-120b`
2. Small Groq – `openai/gpt-oss-20b`
3. Local Ollama – Llama 3.2 (approximately 1.2B parameters, Q8_0)

## Model Comparison

| Model | Coding | Factual Accuracy | Reasoning | Total |
|---|---:|---:|---:|---:|
| Large Groq 120B | 5/5 | 5/5 | 5/5 | 15/15 |
| Small Groq 20B | 5/5 | 5/5 | 5/5 | 15/15 |
| Local Ollama | 5/5 | 4/5 | 1/5 | 10/15 |

## Observations

- Large Groq produced accurate and detailed responses.
- Small Groq performed equally well on all three prompts.
- Local Ollama generated good Java code and answered the factual question correctly.
- Local Ollama struggled with the sheep reasoning question.
- Both Groq models scored higher than the local model in this test.

## Conclusion

The Groq models performed better in this three-prompt evaluation. The local Ollama model provides a way to run an LLM locally, but its reasoning accuracy needs improvement.

*Note: Response timing was not recorded during this comparison.*

## Day 03 Learning

- Learned the difference between open-weight and closed models.
- Installed and ran a local model using Ollama.
- Compared cloud and local LLM responses.
- Evaluated coding, factual accuracy and reasoning.
