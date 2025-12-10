from typing import Any, Callable, Dict, List, Optional, Union
from pydantic import BaseModel

class WorkflowState(BaseModel):
    """
    Base state for the workflow. 
    Users can extend this or just use a raw dict, 
    but Pydantic helps with validation.
    For this assignment, we'll accept a Dict[str, Any] mostly.
    """
    data: Dict[str, Any] = {}

class NodeResult(BaseModel):
    """
    Result returned by a node execution.
    """
    updates: Dict[str, Any]  # State updates to merge
    next_node: Optional[str] = None # Optional dynamic routing

# Type alias for a node function
# Should accept specific args or state, but for simplicity:
# func(state: Dict[str, Any]) -> Dict[str, Any]
NodeFunction = Callable[[Dict[str, Any]], Dict[str, Any]]
