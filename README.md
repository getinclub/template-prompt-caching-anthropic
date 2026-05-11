# Context Caching Implementation

## Objective
Long-context RAG is expensive. Loading a massive 20-page legal contract (approx 10k tokens) into a System Prompt costs a lot of money and latency if done repeatedly.

**Prompt Caching** (supported by Anthropic and Google) solves this by keeping the system prompt in memory. The first call is a "Cache Miss" (you pay to create the cache). The second call is a "Cache Hit" (you pay a fraction of the cost to just read the cache).

Since running this with real paid APIs in a CI/CD pipeline is hard, your task is to **build a mock 'cache hit' interceptor** that simulates how this architecture works under the hood.

## Instructions
1. Open `caching.py`.
2. Implement the `generate` function on the `MockCachedLLM` class.
3. You must hash the incoming `system_prompt` and check if it exists in the class's `cache_store`.
4. If it's a Cache Miss, you set `cache_creation_input_tokens` equal to the length of the string, and store it.
5. If it's a Cache Hit, you set `cache_read_input_tokens` equal to the length of the string, and creation to 0.
6. Run tests using `pytest` to verify your interceptor.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_caching.py
```
