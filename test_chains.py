

import time

from studybuddy1.chains import explain_chain, study_chain


# TEST 1: Explanation Chain
print("\n--- EXPLANATION CHAIN ---")

result = explain_chain.invoke({
    "topic": "Machine Learning",
    "level": "college"
})

print(result)


# TEST 2: Study Chain
print("\n--- STUDY CHAIN ---")

revision = study_chain.invoke({
    "topic": "Neural Networks",
    "level": "college"
})

print(revision)


# TEST 3: Batch Processing
print("\n--- BATCH PROCESSING ---")

topics = [
    {
        "topic": "Artificial Intelligence",
        "level": "college"
    },
    {
        "topic": "Deep Learning",
        "level": "college"
    },
    {
        "topic": "Natural Language Processing",
        "level": "college"
    }
]

# Wait for the previous rate-limit window to reset
time.sleep(25)

results = study_chain.batch(
    topics,
    config={"max_concurrency": 1}
)

for i, result in enumerate(results, start=1):
    print(f"\nTopic {i}:")
    print(result)
