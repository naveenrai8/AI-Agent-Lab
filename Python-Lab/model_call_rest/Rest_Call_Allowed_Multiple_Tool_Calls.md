# Azure OpenAI – Function Calling using REST API

A simple Python implementation demonstrating how to interact with Azure OpenAI models directly using HTTP REST APIs, without relying on frameworks such as LangChain or Google ADK.

## Overview

This project demonstrates the fundamentals of function/tool calling by interacting directly with an Azure OpenAI model.

The model can decide when to invoke a custom function (`get_weather`), generate the required arguments, and consume the tool's response before producing the final answer.

## Features

- Direct interaction with Azure OpenAI using Python `requests`.
- Function calling using the OpenAI-compatible tool definition format.
- Manual tool execution and response handling.
- Support for parallel tool calls.
- Maintains conversation history across multiple interactions.
- Configurable parallel tool calling through command-line arguments.
- Logging and observability using Logfire.

## Prerequisites

- Python 3.9+
- Azure OpenAI endpoint and API key.
- Access to a compatible deployed model.

## Configuration

Set the following environment variables:

```bash
export AZURE_OPENAI_API_KEY="<your-api-key>"
export AZURE_OPENAI_ENDPOINT="<your-endpoint>"
```

## Installation

Install the required dependencies:

```bash
pip install requests logfire
```

Ensure the project includes the `common.logger_wrapper` module.

## Usage

Run the application:

```bash
uv run model_call_rest/rest_call_allowed_multiple_tool_call_model.py
```

By default, parallel tool calling is enabled.

To explicitly enable or disable parallel tool calling:

```bash
uv run model_call_rest/rest_call_allowed_multiple_tool_call_model.p --parallel_tool_call True
```

```bash
uv run model_call_rest/rest_call_allowed_multiple_tool_call_model.p --parallel_tool_call False
```

## How It Works

1. **User Input:** Accepts a user query and appends it to the conversation history.
2. **Model Request:** Sends the conversation, tool definitions, and configuration to the Azure OpenAI Chat Completions API.
3. **Tool Selection:** The model determines whether a tool needs to be invoked and generates the corresponding arguments.
4. **Tool Execution:** The application identifies the requested function and executes it locally.
5. **Tool Response:** Appends the tool result to the conversation using the corresponding `tool_call_id`.
6. **Final Response:** Sends the updated conversation back to the model to generate its final response.

## Example

**User:**
What's the weather like in Bangalore today?

**Model Tool Call:**

```json
{
  "name": "get_weather",
  "arguments": {
    "city": "Bangalore"
  }
}
```

**Tool Response:**

```text
Its hot and humid today in Bangalore
```

**Final Model Response:**

The model uses the tool response to formulate its natural-language answer.

## Key Learning

The objective of this implementation is to understand what happens behind the scenes during function calling:

- How tools are defined and exposed to a model.
- How the model requests tool execution.
- How tool arguments are generated and parsed.
- How tool results are passed back to the model.
- How parallel tool calling is configured and handled.

The implementation intentionally avoids abstraction frameworks to provide a clearer understanding of the underlying request-response lifecycle.
