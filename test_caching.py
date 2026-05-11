# pyrefly: ignore [missing-import]
import pytest
from caching import MockCachedLLM

def test_cache_miss_then_hit():
    llm = MockCachedLLM()
    contract_text = "This is a massive 20 page legal contract..." * 100
    
    # First call (Cache Miss)
    res1 = llm.generate(system_prompt=contract_text, user_prompt="What is clause 1?")
    
    assert res1 is not None, "generate() must return a dictionary"
    assert "usage" in res1, "Response must contain 'usage' dictionary"
    
    usage1 = res1["usage"]
    assert usage1["cache_creation_input_tokens"] == len(contract_text), "First call should create cache based on string length"
    assert usage1["cache_read_input_tokens"] == 0, "First call should have 0 read tokens"
    
    # Second call (Cache Hit)
    res2 = llm.generate(system_prompt=contract_text, user_prompt="What is clause 2?")
    
    assert res2 is not None, "generate() must return a dictionary"
    usage2 = res2["usage"]
    assert usage2["cache_creation_input_tokens"] == 0, "Second call should not create cache again"
    assert usage2["cache_read_input_tokens"] == len(contract_text), "Second call should read from cache"

def test_different_system_prompts():
    llm = MockCachedLLM()
    prompt_a = "Document A"
    prompt_b = "Document B"
    
    # These are two different system prompts, so both should miss the cache
    res_a = llm.generate(system_prompt=prompt_a, user_prompt="Query")
    res_b = llm.generate(system_prompt=prompt_b, user_prompt="Query")
    
    assert res_a["usage"]["cache_creation_input_tokens"] == len(prompt_a)
    assert res_b["usage"]["cache_creation_input_tokens"] == len(prompt_b), "Different prompts must miss the cache"
