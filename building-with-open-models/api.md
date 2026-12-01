# Accessing a Model Via API

We will use [OpenRouter](https://openrouter.ai/).

You can browse the [free model catalog](https://openrouter.ai/models?variant=free) on OpenRouter.

We will use **Nemotron 3.5 Lightning** (`nvidia/nemotron-3.5-lightning:free`).

## 1 - Access via Playground

Open the model in the playground:

https://openrouter.ai/nvidia/nemotron-3.5-lightning:free

Send a sample prompt:

> hello

Make sure the model responds.

## 2 - Test Your API Key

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

A successful response contains a `choices` array with the model's answer.

The Python examples use `OPENAI_API_KEY` for the same key, because that is the
variable name the OpenAI SDK reads.

## 3 - Call the Model from Python

See the [api-1](api-1/README.md) example.
