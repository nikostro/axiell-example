# 🚀 OpenRouter Setup Guide

## Get GPT-4.1 Access via OpenRouter

This guide will help you set up the Axiell Collections Support Assistant to use GPT-4.1 through OpenRouter, which provides access to the latest AI models at competitive rates.

## 🔑 Getting Your OpenRouter API Key

### 1. Create an OpenRouter Account
1. Visit [https://openrouter.ai](https://openrouter.ai)
2. Click "Sign Up" and create an account
3. Verify your email address

### 2. Get Your API Key
1. Log in to your OpenRouter dashboard
2. Navigate to "API Keys" section
3. Click "Create API Key"
4. Copy your API key (starts with `sk-or-`)

### 3. Add Credits (Optional)
- OpenRouter offers free credits for new users
- You can add more credits as needed
- Pricing is typically lower than OpenAI direct

## ⚙️ Configuration

### Option 1: Environment Variables
Set these environment variables:

```bash
export OPENROUTER_API_KEY="sk-or-your-api-key-here"
export OPENROUTER_MODEL="openai/gpt-4.1"
export OPENROUTER_MAX_TOKENS="1000"
export OPENROUTER_TEMPERATURE="0.7"
```

### Option 2: .env File
Create a `.env` file in your project directory:

```bash
# OpenRouter Configuration
OPENROUTER_API_KEY=sk-or-your-api-key-here
OPENROUTER_MODEL=openai/gpt-4.1
OPENROUTER_MAX_TOKENS=1000
OPENROUTER_TEMPERATURE=0.7

# OpenAI Fallback (optional)
OPENAI_API_KEY=your-openai-key-here
OPENAI_MODEL=gpt-4
```

### Option 3: Automated Setup
Run the setup script:

```bash
python setup.py
```

Then edit the generated `.env` file with your actual API keys.

## 🧪 Testing Your Setup

### Run the OpenRouter Test
```bash
python test_openrouter.py
```

This will verify:
- ✅ API key configuration
- ✅ Model configuration
- ✅ Configuration validation
- ✅ API connection setup

### Expected Output
```
🏛️ OpenRouter Integration Test Suite
==================================================

🧪 Testing OpenRouter Configuration...
  ✅ OPENROUTER_API_KEY: Configured
  ✅ OPENROUTER_MODEL: openai/gpt-4.1

🧪 Testing OpenAI Fallback Configuration...
  ✅ OPENAI_API_KEY: Configured
  ✅ OPENAI_MODEL: gpt-4

🧪 Testing API Connection Setup...
  ✅ OpenRouter config loaded
  ✅ OpenAI config loaded
  ✅ Configuration validation passed

==================================================
📊 Test Results: 3/3 tests passed
🎉 All tests passed! OpenRouter integration is ready.
```

## 🚀 Launch the Application

Once configured, launch your support assistant:

```bash
streamlit run app.py
```

The application will automatically:
1. Detect your OpenRouter configuration
2. Use GPT-4.1 for AI responses
3. Fall back to OpenAI if OpenRouter is unavailable
4. Display which service is being used in the interface

## 🔧 Troubleshooting

### Common Issues

#### "OpenRouter API error: 401 - Unauthorized"
- Check your API key is correct
- Ensure the key starts with `sk-or-`
- Verify your account has credits

#### "OpenRouter API error: 429 - Rate Limited"
- You've exceeded your rate limits
- Wait a moment and try again
- Consider upgrading your plan

#### "Model not found"
- Verify `OPENROUTER_MODEL=openai/gpt-4.1`
- Check available models at [OpenRouter Models](https://openrouter.ai/models)

#### Fallback to OpenAI
- If OpenRouter fails, the app will use OpenAI
- Ensure you have a valid OpenAI API key configured
- Check the console for fallback messages

### Getting Help

- **OpenRouter Support**: [https://openrouter.ai/support](https://openrouter.ai/support)
- **Model Documentation**: [https://openrouter.ai/docs](https://openrouter.ai/docs)
- **API Reference**: [https://openrouter.ai/docs/api](https://openrouter.ai/docs/api)

## 💰 Cost Comparison

### OpenRouter Pricing (GPT-4.1)
- **Input**: $0.01 per 1K tokens
- **Output**: $0.03 per 1K tokens
- **Free Credits**: Available for new users

### OpenAI Direct Pricing (GPT-4)
- **Input**: $0.03 per 1K tokens
- **Output**: $0.06 per 1K tokens
- **No Free Credits**: Pay-as-you-go only

### Savings
- **Input**: ~67% cheaper
- **Output**: ~50% cheaper
- **Total**: Significant cost reduction for high usage

## 🔒 Security & Privacy

### OpenRouter Security
- **API Key**: Stored in environment variables only
- **Data**: No conversation data is stored by OpenRouter
- **Compliance**: SOC 2 Type II certified
- **Privacy**: GDPR compliant

### Best Practices
- Never commit API keys to version control
- Use environment variables or .env files
- Rotate API keys regularly
- Monitor usage in OpenRouter dashboard

## 📊 Monitoring Usage

### OpenRouter Dashboard
1. Log in to [OpenRouter Dashboard](https://openrouter.ai/dashboard)
2. View your usage statistics
3. Monitor API calls and costs
4. Set up usage alerts

### Usage Metrics
- **Total Requests**: Number of API calls
- **Token Usage**: Input and output tokens consumed
- **Cost**: Current billing amount
- **Rate Limits**: Current usage vs. limits

---

**Ready to use GPT-4.1 with OpenRouter? Follow the steps above and enjoy faster, more cost-effective AI support!** 🚀
