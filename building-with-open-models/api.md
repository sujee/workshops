# Accessing Model Via API

We will use [OpenRouter](https://openrouter.ai/)

You can see [free model catalog](https://openrouter.ai/models?variant=free) in Open Router.

We will use **nemtron ligtning**

## 1 - Access Via Playground

https://openrouter.ai/nvidia/nemotron-3.5-lightning:free

Give it a sample prompt

> hello

And make sure the model responds


## 2 - Testing your API Key

```bash
export OPENROUTER_API_KEY=your_api_key_goes_here

curl https://openrouter.ai/api/v1/chat/completions \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $OPENROUTER_API_KEY" \
    -d '{
    "model": "nvidia/nemotron-3.5-lightning:free",
    "messages": [
      {
        "role": "user",
        "content": "how many planets are in the Solar system?"
      }
    ],
    "reasoning": {
      "enabled": true
    }
}'
```

## 3 - Sample Python application
