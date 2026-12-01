# Coding with OpenCode

[OpenCode](https://opencode.ai/) is an open source coding agent that runs in your terminal, as a desktop app, or in the
browser. It ships with free models you can use right away — no API key, no credits, no local model to download. You can
add other providers later, including [Nebius Token Factory](https://tokenfactory.nebius.com/) or local models via Ollama.

This guide gets you from zero to your first task.

## Prerequisites

- macOS or Linux (Windows: use WSL, or the standalone binary)
- A free OpenCode account, created during setup by signing in

No credit card is needed for the free models.

## Step 1: Install

Pick one:

```bash
# curl
curl -fsSL https://opencode.ai/v2/install | bash

# Homebrew
brew install anomalyco/tap/opencode-v2

# npm
npm install -g @opencode/cli
```

Check that it is on your `PATH`:

```bash
opencode --version
```

## Step 2: Start it in a project

OpenCode reads and edits files in the directory you launch it from. Start in the repo (or scratch directory) you want to
work on:

```bash
cd ~/code/my-project
opencode
```

The first screen is the prompt. Type a request and press **Enter**.

## Step 3: Connect the free models

Inside OpenCode:

1. Run `/connect`.
2. Select **OpenCode**, then sign in with an OpenCode account. If you don't have one, create it during sign-in.
3. Run `/models` and pick a free model. **DeepSeek V4.1 Flash Free** is a good default: it is free and its provider
   keeps no data. Stealth models such as **Big Pickle** are also free, but may use your data during their trial.

That's it — the model is ready to use. You sign in once per machine, not per project.

Free models are clearly marked and cost nothing to run. A few things to know:

- They are offered for a limited time, so the list changes. See
  [available free models](https://opencode.ai/console/models#free-models).
- Free does not always mean private: some of them collect data during their free period to improve the model. The model
  page states the policy.
- To hide free models and use only paid ones, set `OPENCODE_DISABLE_FREE_MODELS=1`.

## Step 4: Give it a task

Ask for something small and checkable:

```text
Explain how this project is structured, then list the three files I should read first.
```

OpenCode will read files, propose changes, and ask before running commands or writing files. Review each step.

## Everyday use

| I want to...                     | Do this                                     |
| -------------------------------- | ------------------------------------------- |
| Attach a file to the prompt      | Type `@` and pick a file                    |
| Run a shell command              | Start the prompt with `!`, e.g. `!git status` |
| See all slash commands           | Type `/`                                    |
| Switch model                     | `/models` or **Ctrl+X** then **M**          |
| Switch agent (plan / build)      | **Shift+Tab** or `/agents`                  |
| Start a fresh conversation       | `/new`                                      |
| Undo the last turn               | `/undo`                                     |
| Copy a command from the session  | **Ctrl+X** then **E** opens `$EDITOR`       |

Press **Esc** to interrupt the agent while it is working.

## Give it project context

Add an `AGENTS.md` file to your repository with build commands, conventions, and anything the agent should always know:

```md
# Project instructions

- Run `npm test` before proposing a commit.
- Keep API handlers in `src/api`.
- Do not edit files in `dist/`.
```

Commit it so everyone on the team gets the same behaviour. A global `~/.config/opencode/AGENTS.md` applies everywhere.

## Optional: use other providers

The free models are enough to get started. When you want a specific open model, a larger context window, or a local
setup, add another provider:

- **Nebius Token Factory** — hosted open models with an API key. See [token-factory.md](token-factory.md). Run
  `/connect`, pick **Nebius Token Factory**, paste the key.
- **Ollama** — fully local models. Start Ollama and pull a model, then OpenCode discovers it:

  ```bash
  ollama serve
  ollama pull qwen3:8b
  ```

  Run `/models` to select it.

Switch between all of them with `/models` at any time.

## Run without the TUI

Useful for scripts and quick checks:

```bash
opencode run "List the TODOs in this repo"
```

Add `--model provider/model` to pick a model and `--auto` to approve file writes without prompting. Only use `--auto`
in a scratch directory.

## Learn more

- [OpenCode documentation](https://opencode.ai/docs/)
- [Free models](https://opencode.ai/console/models#free-models)
- [Providers and models](https://opencode.ai/docs/providers/)
- [CLI and terminal interface](https://opencode.ai/docs/cli/)
- [Token Factory setup for coding agents](https://github.com/nebius/token-factory-cookbook/tree/main/coding)
