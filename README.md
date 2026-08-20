# chat_bot

A crewAI project using JSON-first configuration.

## Overview

This project is a knowledge-aware chatbot built with CrewAI. It uses a helpful
assistant agent to answer a user's question and consults the configured local
knowledge sources when they contain relevant information. The knowledge
sources include a user information text file and a PDF about instruction sets
and addressing modes, allowing the assistant to answer both personal-context
questions and course-related questions.

The crew is configured to run one task sequentially. The task receives a
question, retrieves relevant knowledge for the assistant, and produces a clear
and helpful response. The project uses Google's Gemini model and Gemini
embeddings, so a valid Google API key is required at runtime.

## Running

### Prerequisites

- Python 3.10 through 3.13
- A working CrewAI installation and the dependencies in `pyproject.toml`
- A Google Generative AI API key

Install the project dependencies from this folder with:

```bash
uv sync
```

Copy `.env.example` to `.env` and set `GEMINI_API_KEY` to your Google Generative
AI API key. Do not commit the `.env` file or any API keys to source control.

### Start the chatbot

```bash
crewai run
```

When prompted, enter the question you want the assistant to answer. CrewAI
uses the `question` input defined in `crew.jsonc` and executes the configured
task with the `helpful_assistant` agent.

## Knowledge Sources

The assistant currently uses two local knowledge sources:

- `knowledge/user_information.txt` - User-provided personal context
- `knowledge/Chapter 12-13 -  Instruction Sets & Addressing Modes.pdf` - Course
	material about instruction sets and addressing modes

These files are loaded by `knowledge/knowledge_sources.py` and referenced by
the agent configuration in `agents/helpful_assistant.jsonc`. Replace the local
files with your own sources when adapting the project, while keeping the paths
in the configuration synchronized.

The knowledge files are ignored by Git because the text file contains personal
information and the PDF may be copyrighted course material. If either file is
already tracked by Git, adding it to `.gitignore` will not remove it from the
repository; remove it from tracking separately with `git rm --cached` before
committing, without deleting your local copy.

## Configuration

- `crew.jsonc` defines the crew, task, sequential process, and embedding model.
- `agents/helpful_assistant.jsonc` defines the assistant's role, Gemini model,
	behavior, and knowledge sources.
- `knowledge/knowledge_sources.py` creates the text and PDF knowledge-source
	objects consumed by the agent.
- `.env.example` documents environment variables that can be copied into a
	local `.env` file.

The JSONC files contain comments, so preserve the JSONC format when editing
them. The `knowledge_sources` paths are resolved relative to the project
knowledge directory used by CrewAI.

## Example Questions

- "What personal information is available about the user?"
- "What are instruction sets?"
- "Explain the difference between immediate and direct addressing modes."

The assistant should use retrieved knowledge when it is relevant and should
not claim that information is unavailable when it is present in the configured
sources.

## Project Structure

- `agents/` - Agent definitions (JSONC)
- `crew.jsonc` - Crew definition with tasks and configuration
- `tools/` - Custom tools (Python)
- `knowledge/` - Knowledge files for agents

> **Note:** `custom:<name>` tool references execute `tools/<name>.py` as local
> Python code when the crew loads. Only run crew projects from sources you
> trust.
