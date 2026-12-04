# Building with Open Models

A hands-on workshop on accessing, exploring and building applications with open models.

**Conventions used:** 🛠️ Action | ✅ Checkpoint | 📚 Reference

## 🛠️ 1 - Get Access to an Open Model

**Goal:** Get access to at least one open model that you can use throughout this workshop.

| Option | Effort | Requirements |
|---|---|---|
| Access via API (Recommended) | Easy | Internet connection, API key |
| Run locally | Medium | Sufficient memory, GPU recommended |

We will use API access for this workshop.

Resources for discovering models and inference providers:

- [models.dev](https://models.dev/models/) - extensive catalog of models and providers.
- [openmodels.run](https://openmodels.run/)

**Free-tier API access**

Check these lists for free-tier providers:

- https://github.com/12britz/awesome-free-models#-free-api-providers
- https://github.com/mnfst/awesome-free-llm-apis

We will use **[OpenRouter](https://openrouter.ai/)** for free access.

🛠️ **Action:**

- [ ] Go to [OpenRouter](https://openrouter.ai/)
- [ ] Create an account and generate an API key.
- [ ] Identify a model you want to use. We will use Nemotron 3.5 Lightning below.
- [ ] Note down the model ID and API base URL.

✅ **Checkpoint:** You have an API key and know which model you will use.

## 🛠️ 2 - Call the Model from the API

**Goal:** Test your API key with `curl`, then call the same model from a small Python program.

See [Accessing a Model via API](api.md).

✅ **Checkpoint:** The `curl` request returns a completion and `api-1` runs.

## 🛠️ 3 - Build a Starter Agent

**Goal:** Give the model a tool and let it decide when to use it.

See the [agent-1](agent-1/README.md) example.

✅ **Checkpoint:** `agent-1` answers a question by calling its `add` tool.

## 🛠️ 4 - Research with a Deep Agent

**Goal:** Let the agent research a question on the web and write a report.

See the [agent-2-research](agent-2-research/README.md) example. It starts with DuckDuckGo search, which needs no search API key, and then shows the same agent with [Tavily](agent-2-research/tavily.md).

✅ **Checkpoint:** The agent saves a report to `output/report.md`.

## 5 - Coding with Open Models

See [coding with open models](../coding-with-open-models/README.md)

## 📚 Reference

### Run Models Locally

You can also download and run open models on your own hardware.

🛠️ **Action:**

- [ ] Install Ollama or LM Studio.
- [ ] Select and download a model suitable for your hardware.
- [ ] Run the model locally.
- [ ] Verify that you can interact with the model.

**📚 References:**

Tools for running models locally:

- [Ollama](https://ollama.com/)
- [LM Studio](https://lmstudio.ai/)

Finding open-weight models:

- [Awesome Free Models](https://github.com/12britz/awesome-free-models#-open-weight-models)
- [Hugging Face](https://huggingface.co/models)
