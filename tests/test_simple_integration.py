#!/usr/bin/env python3
"""
Pytest integration tests for OpenRouter
Tests actual API calls to verify the integration works
"""

import os
import pytest
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@pytest.fixture
def openrouter_config():
    """Fixture to check OpenRouter configuration"""
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key or api_key == "your_openrouter_api_key_here":
        pytest.skip("OPENROUTER_API_KEY not configured")
    return {
        "api_key": api_key,
        "base_url": "https://openrouter.ai/api/v1",
        "model": "openai/gpt-4.1"
    }


@pytest.fixture
def openrouter_headers(openrouter_config):
    """Fixture for OpenRouter API headers"""
    return {
        "Authorization": f"Bearer {openrouter_config['api_key']}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://axiell.com",
        "X-Title": "Axiell Collections Support Assistant"
    }


def test_context_file_loading():
    """Test that context files are loaded correctly"""
    try:
        import app
        context = app.get_axiell_context()
    except ImportError:
        pytest.skip("App module not available for import")
    
    # Check that context contains expected sections
    assert "You are a customer support assistant at Axiell" in context
    assert "About Axiell:" in context
    assert "About Axiell Intelligence:" in context
    
    # Check that context contains specific information
    assert "Founded in 1983" in context
    assert "Axiell Collections" in context
    assert "AI-powered collections enrichment" in context
    
    # Check that context is substantial
    assert len(context) > 500, "Context should be substantial in length"


def test_openrouter_api_connection(openrouter_config, openrouter_headers):
    """Test basic OpenRouter API connection"""
    url = f"{openrouter_config['base_url']}/chat/completions"
    
    payload = {
        "model": openrouter_config["model"],
        "messages": [
            {"role": "user", "content": "Say 'Hello from Axiell Collections Support Assistant!'"}
        ],
        "max_tokens": 50,
        "temperature": 0.7
    }
    
    response = requests.post(url, headers=openrouter_headers, json=payload, timeout=30)
    
    assert response.status_code == 200, f"API call failed: {response.status_code} - {response.text}"
    
    response_data = response.json()
    content = response_data["choices"][0]["message"]["content"]
    
    # Verify response contains expected content
    assert "Axiell" in content or "Hello" in content, f"Unexpected response: {content}"


def test_openrouter_model_access(openrouter_config, openrouter_headers):
    """Test access to OpenRouter models endpoint"""
    url = f"{openrouter_config['base_url']}/models"
    
    response = requests.get(url, headers=openrouter_headers, timeout=30)
    
    assert response.status_code == 200, f"Models endpoint failed: {response.status_code}"
    
    models_data = response.json()
    models = [model["id"] for model in models_data.get("data", [])]
    
    # Check that we have access to models
    assert len(models) > 0, "No models available"
    
    # Check for specific target models
    target_models = ["openai/gpt-4.1", "openai/gpt-4"]
    found_models = [model for model in target_models if model in models]
    
    assert len(found_models) > 0, f"None of the target models found. Available: {models[:5]}..."


def test_axiell_context_integration(openrouter_config, openrouter_headers):
    """Test that Axiell context works with OpenRouter"""
    try:
        import app
        context = app.get_axiell_context()
    except ImportError:
        pytest.skip("App module not available for import")
    
    # Verify context contains information from both files
    assert "customer support assistant at Axiell" in context, "Context should identify as Axiell support assistant"
    assert "About Axiell:" in context, "Context should contain Axiell company information"
    assert "About Axiell Intelligence:" in context, "Context should contain Axiell Intelligence information"
    
    url = f"{openrouter_config['base_url']}/chat/completions"
    
    payload = {
        "model": openrouter_config["model"],
        "messages": [
            {"role": "system", "content": context},
            {"role": "user", "content": "What is Axiell Collections and how can it help with user management?"}
        ],
        "max_tokens": 200,
        "temperature": 0.7
    }
    
    response = requests.post(url, headers=openrouter_headers, json=payload, timeout=30)
    
    assert response.status_code == 200, f"Axiell context test failed: {response.status_code}"
    
    response_data = response.json()
    content = response_data["choices"][0]["message"]["content"]
    
    # Check for Axiell-specific content in response
    axiell_keywords = ["Axiell", "Collections", "user management", "museum", "archive"]
    found_keywords = [keyword for keyword in axiell_keywords if keyword.lower() in content.lower()]
    
    assert len(found_keywords) >= 2, f"Response doesn't contain enough Axiell keywords. Found: {found_keywords}"


def test_error_handling(openrouter_config, openrouter_headers):
    """Test error handling with invalid requests"""
    url = f"{openrouter_config['base_url']}/chat/completions"
    
    # Test with invalid model
    payload = {
        "model": "invalid-model-name",
        "messages": [
            {"role": "user", "content": "Test message"}
        ],
        "max_tokens": 50
    }
    
    response = requests.post(url, headers=openrouter_headers, json=payload, timeout=30)
    
    # Should get an error response
    assert response.status_code != 200, "Unexpected success with invalid model"
    
    # Check error message
    try:
        error_data = response.json()
        assert "error" in error_data, "No error information in response"
    except:
        # Some APIs return plain text errors
        assert len(response.text) > 0, "No error response received"


def test_token_usage_tracking(openrouter_config, openrouter_headers):
    """Test that token usage is properly tracked"""
    url = f"{openrouter_config['base_url']}/chat/completions"
    
    payload = {
        "model": openrouter_config["model"],
        "messages": [
            {"role": "user", "content": "This is a test message for token counting."}
        ],
        "max_tokens": 100,
        "temperature": 0.7
    }
    
    response = requests.post(url, headers=openrouter_headers, json=payload, timeout=30)
    
    assert response.status_code == 200, f"Token usage test failed: {response.status_code}"
    
    response_data = response.json()
    usage = response_data.get("usage", {})
    
    # Check that usage information is present
    assert "prompt_tokens" in usage, "Prompt tokens not tracked"
    assert "completion_tokens" in usage, "Completion tokens not tracked"
    assert "total_tokens" in usage, "Total tokens not tracked"
    
    # Verify token counts are reasonable
    assert usage["prompt_tokens"] > 0, "Prompt tokens should be greater than 0"
    assert usage["completion_tokens"] > 0, "Completion tokens should be greater than 0"
    assert usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"], "Total tokens should equal sum of prompt and completion"


def test_cost_estimation(openrouter_config, openrouter_headers):
    """Test cost estimation based on token usage"""
    url = f"{openrouter_config['base_url']}/chat/completions"
    
    payload = {
        "model": openrouter_config["model"],
        "messages": [
            {"role": "user", "content": "Calculate the cost for this message."}
        ],
        "max_tokens": 50,
        "temperature": 0.7
    }
    
    response = requests.post(url, headers=openrouter_headers, json=payload, timeout=30)
    
    assert response.status_code == 200, f"Cost estimation test failed: {response.status_code}"
    
    response_data = response.json()
    usage = response_data.get("usage", {})
    
    # Calculate estimated cost (OpenRouter GPT-4.1 pricing)
    prompt_tokens = usage.get("prompt_tokens", 0)
    completion_tokens = usage.get("completion_tokens", 0)
    
    input_cost = (prompt_tokens / 1000) * 0.01  # $0.01 per 1K tokens
    output_cost = (completion_tokens / 1000) * 0.03  # $0.03 per 1K tokens
    total_cost = input_cost + output_cost
    
    # Verify cost calculation is reasonable
    assert total_cost >= 0, "Cost should be non-negative"
    assert total_cost < 1.0, "Cost should be reasonable for this request"


@pytest.mark.slow
def test_rate_limiting(openrouter_config, openrouter_headers):
    """Test rate limiting behavior (marked as slow)"""
    url = f"{openrouter_config['base_url']}/chat/completions"
    
    payload = {
        "model": openrouter_config["model"],
        "messages": [
            {"role": "user", "content": "Quick test message"}
        ],
        "max_tokens": 20,
        "temperature": 0.7
    }
    
    # Make a few quick requests
    responses = []
    for i in range(3):
        try:
            response = requests.post(url, headers=openrouter_headers, json=payload, timeout=30)
            responses.append(response.status_code)
            
            # Small delay between requests
            import time
            time.sleep(0.5)
            
        except Exception as e:
            responses.append(None)
    
    # Check results
    successful_requests = [r for r in responses if r == 200]
    rate_limited = [r for r in responses if r == 429]
    
    # Should have at least 2 successful requests or detect rate limiting
    assert len(successful_requests) >= 2 or len(rate_limited) > 0, "Unexpected rate limiting behavior"


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, "-v"])
