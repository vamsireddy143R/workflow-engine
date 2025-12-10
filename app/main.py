from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import uuid

from app.engine.graph import Graph
from app.workflows.code_review import create_code_review_workflow

app = FastAPI(title="AI Agent Workflow Engine")

# In-memory storage
GRAPHS: Dict[str, Graph] = {}
RUNS: Dict[str, Dict[str, Any]] = {}

# Pre-load the sample workflow
code_review_graph = create_code_review_workflow()
GRAPHS["code_review"] = code_review_graph

class GraphCreateRequest(BaseModel):
    name: str
    description: Optional[str] = None
    # For dynamic graphs, we'd need a complex schema here.
    # For now, we mainly rely on pre-registered graphs or simple assembly.
    
class RunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]

@app.post("/graph/create")
async def create_graph(request: GraphCreateRequest):
    # In this simplified version, we just acknowledge the creation.
    # A full implementation would parse nodes/edges from the request.
    # Since we pre-loaded "code_review", we'll just return a dummy ID or 
    # if the user asks for "code_review" specifically, we confirm it exists.
    
    graph_id = str(uuid.uuid4())
    # Placeholder for dynamic creation logic
    # GRAPHS[graph_id] = ... 
    
    return {"graph_id": graph_id, "message": "Dynamic graph creation reserved for future extension. Use 'code_review' as graph_id."}

@app.post("/graph/run")
async def run_graph(request: RunRequest):
    graph_id = request.graph_id
    if graph_id not in GRAPHS:
        raise HTTPException(status_code=404, detail=f"Graph '{graph_id}' not found. Try 'code_review'.")
    
    graph = GRAPHS[graph_id]
    run_id = str(uuid.uuid4())
    
    # Store initial status
    RUNS[run_id] = {"status": "running", "state": request.initial_state}
    
    try:
        # Run the graph
        result = await graph.run(request.initial_state)
        
        # Update run record
        RUNS[run_id] = {
            "status": "completed",
            "final_state": result["state"],
            "execution_log": result["log"]
        }
        
        return {
            "run_id": run_id,
            "status": "completed",
            "final_state": result["state"],
            "execution_log": result["log"]
        }
        
    except Exception as e:
        RUNS[run_id] = {"status": "failed", "error": str(e)}
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/graph/state/{run_id}")
async def get_run_state(run_id: str):
    if run_id not in RUNS:
        raise HTTPException(status_code=404, detail="Run ID not found")
    
    return RUNS[run_id]

@app.get("/")
async def root():
    return {"message": "Welcome to the AI Agent Workflow Engine. Use /docs to see APIs."}
