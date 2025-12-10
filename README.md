# AI Agent Workflow Engine

A simplified backend engine for defining and executing agent workflows, inspired by LangGraph. Built with Python and FastAPI.

## Project Structure

- `app/engine/`: Core graph engine logic (Nodes, Edges, Loop support).
- `app/workflows/`: Sample workflows (e.g., Code Review mini-agent).
- `app/tools/`: Registry for agent tools.
- `app/main.py`: FastAPI entry point.

## Features

- **Directed Acyclic & Cyclic Graphs**: Supports linear flows, branching, and looping.
- **State Management**: Shared dictionary state passed between nodes.
- **REST API**: Create graphs (stub), run workflows, and inspect state.
- **Async Support**: Engine handles async node execution.
- **Clean Architecture**: Separation of engine, workflows, and tools.

## Design Decisions

1.  **In-Memory Storage**:
    - *Why*: Simplicity and speed for this assignment.
    - *Future*: Easily swappable for SQLite or PostgreSQL.

2.  **API Graph Creation**:
    - *Decision*: The `/graph/create` endpoint currently stubs dynamic creation.
    - *Reasoning*: Passing arbitrary code (nodes) via JSON is unsafe. A production version would use a registry of pre-defined node types that can be assembled via JSON.

## How to Run

1.  **Install Dependencies**:
    ```bash
    pip install fastapi uvicorn pydantic
    ```

2.  **Start the Server**:
    ```bash
    uvicorn app.main:app --reload
    ```

3.  **Test the "Code Review" Workflow**:
    You can use `curl` or Postman.
    
    **Endpoint**: `POST http://127.0.0.1:8000/graph/run`
    
    **Payload**:
    ```json
    {
      "graph_id": "code_review",
      "initial_state": {
        "code": "def complex_function():\n    # complex logic\n    pass\n\ndef simple():\n    pass"
      }
    }
    ```

## Example Workflow: Code Review

The built-in `code_review` workflow demonstrates a loop:
1.  **Extract Functions**: Identifies python functions in the input text.
2.  **Check Complexity**: Assigns a mock complexity score.
3.  **Detect Issues**: Flags functions with high complexity or missing docs.
4.  **Suggest Improvements**: Generates suggestions.
5.  **Loop**: If the quality score is below threshold, it loops back to check again (simulating refinement).

## Future Improvements

- Persistent storage (PostgreSQL) instead of in-memory.
- Dynamic graph definition parsing from JSON config.
- Real LLM integration for code analysis.
