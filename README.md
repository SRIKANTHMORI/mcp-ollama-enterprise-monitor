# MCP + Ollama Enterprise System Monitoring Agent

An AI-powered system monitoring assistant built using **Model Context Protocol (MCP)**, **Ollama**, and **Python**.

This project demonstrates how a locally running Large Language Model (LLM) can interact with system-monitoring tools through MCP to retrieve real system information and respond to natural-language questions.

## Project Overview

Traditional system monitoring often requires engineers to execute multiple Linux commands and manually interpret their outputs.

This project introduces an AI-assisted approach where users can ask questions in natural language, and the agent selects and invokes the appropriate MCP tool to retrieve system information.

The current implementation monitors the **Ubuntu environment running under WSL2**.

## Architecture

```text
          User
           |
           v
     Python AI Agent
           |
           v
      Ollama LLM
      Qwen 2.5:1.5B
           |
           v
    MCP Client (stdio)
           |
           v
       MCP Server
           |
     +-----+-----+
     |     |     |
     v     v     v
  System Memory Disk
   Info   Info  Info
     |     |     |
     +-----+-----+
           |
           v
     System Results
           |
           v
    AI-generated Response
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Agent and MCP implementation |
| Model Context Protocol (MCP) | Standardized tool integration |
| Ollama | Local LLM runtime |
| Qwen 2.5:1.5B | Local language model |
| Linux / Ubuntu WSL2 | System monitoring environment |
| HTTPX | HTTP communication |

## MCP Tools

The MCP server currently exposes three tools:

| Tool | Description |
|---|---|
| `get_system_info` | Retrieves hostname, operating system, architecture and kernel information |
| `get_memory_info` | Retrieves system memory information |
| `get_disk_info` | Retrieves disk usage information |

## Project Structure

```text
mcp-ollama-enterprise-monitor/
│
├── agent.py
├── server.py
├── test_ollama.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3
- Ubuntu running under WSL2 (or a compatible Linux environment)
- Ollama installed and running
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SRIKANTHMORI/mcp-ollama-enterprise-monitor.git
cd mcp-ollama-enterprise-monitor
```

### 2. Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the Ollama model

```bash
ollama pull qwen2.5:1.5b
```

Ensure that Ollama is running and accessible from the Ubuntu environment.

### 5. Test Ollama connectivity

```bash
python test_ollama.py
```

### 6. Start the monitoring agent

```bash
python agent.py
```

The agent starts the MCP server, discovers the available tools and allows the user to interact with the monitoring capabilities using natural language.

## Example Interaction

**User:**

```text
Get the system information of this machine,
including hostname, operating system,
architecture and kernel.
```

**MCP tool invoked:**

```text
get_system_info
```

**Example result:**

```json
{
  "hostname": "DESKTOP-B7AERIJ",
  "operating_system": "Linux",
  "architecture": "x86_64",
  "kernel": "6.18.58.1-microsoft-standard-WSL2"
}
```

The agent uses the tool result to formulate a response.

## Execution Flow

1. User enters a natural-language query.
2. Python agent sends the query and available tool definitions to Ollama.
3. The LLM determines whether an MCP tool should be invoked.
4. MCP client communicates with the MCP server over standard input/output (stdio).
5. MCP server executes the requested system-monitoring function.
6. Tool results are returned to the agent.
7. The agent presents the result to the user.

## Why MCP?

Model Context Protocol provides a standard way for AI applications to connect with external tools and data sources.

Instead of hardcoding every monitoring capability inside the LLM, MCP separates the AI agent from the tools that perform actual operations.

This architecture can be extended to enterprise monitoring, infrastructure automation, operational support and platform engineering.

## Current Scope and Limitations

- Monitoring currently targets the Ubuntu environment running under WSL2, not the complete Windows host.
- Three system-monitoring tools are implemented.
- Ollama provides local LLM inference.
- This is a learning and prototype project, not yet a production-ready enterprise monitoring platform.

## Future Enhancements

- CPU utilization and process monitoring.
- Network and service health monitoring.
- Docker and Kubernetes monitoring.
- Log analysis and anomaly detection.
- Integration with enterprise observability platforms.
- Alerting and automated remediation workflows.
- Role-based access control and audit logging.

## Learning Outcomes

Through this project, I explored:

- Building an MCP server using Python.
- Connecting an MCP client to an AI agent.
- Integrating a local LLM through Ollama.
- Implementing tool discovery and invocation.
- Separating AI reasoning from tool execution.
- Exploring agent-based enterprise monitoring architectures.

## Author

**Srikanth Morishetti**

Integration & Cloud Architecture | Enterprise Integration | AI and Agentic Systems

GitHub: https://github.com/SRIKANTHMORI
