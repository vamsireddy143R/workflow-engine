import asyncio
from typing import Dict, Any, Callable, Optional, List
from app.engine.types import NodeFunction

class Graph:
    """
    A simple workflow engine that manages nodes, edges, state, and execution flow.
    Supports:
    - Linear chains (A -> B)
    - Conditional branching (A -> B if x else C)
    - Looping (A -> B -> A)
    """
    def __init__(self):
        self.nodes: Dict[str, NodeFunction] = {}
        self.edges: Dict[str, str] = {}  # output_node -> input_node
        self.conditional_edges: Dict[str, Callable[[Dict[str, Any]], str]] = {}
        self.entry_point: Optional[str] = None

    def add_node(self, name: str, func: NodeFunction):
        """Register a node with a name and a function."""
        self.nodes[name] = func

    def set_entry_point(self, name: str):
        """Set the starting node of the graph."""
        self.entry_point = name

    def add_edge(self, start_key: str, end_key: str):
        """Add a direct edge from one node to another."""
        self.edges[start_key] = end_key

    def add_conditional_edge(self, start_key: str, condition: Callable[[Dict[str, Any]], str]):
        """
        Add a conditional edge. 
        The 'condition' function takes the current state and returns the name of the next node.
        """
        self.conditional_edges[start_key] = condition

    async def run(self, initial_state: Dict[str, Any]) -> Dict[str, Any]:
        if not self.entry_point:
            raise ValueError("No entry point set for the graph.")

        current_node_name = self.entry_point
        state = initial_state.copy()
        execution_log = []

        visited_counts = {} # Simple loop detection or safety breaker could go here
        step_count = 0
        MAX_STEPS = 50 # Safety limit for loops

        while current_node_name and step_count < MAX_STEPS:
            if current_node_name not in self.nodes:
                raise ValueError(f"Node '{current_node_name}' not found in graph.")

            # Execute Node
            node_func = self.nodes[current_node_name]
            
            # Support both async and sync nodes
            if asyncio.iscoroutinefunction(node_func):
                result = await node_func(state)
            else:
                result = node_func(state)
            
            # Update state
            state.update(result)
            execution_log.append({
                "step": step_count,
                "node": current_node_name,
                "output": result
            })
            step_count += 1

            # Determine next node
            # 1. Check if there's a conditional edge
            if current_node_name in self.conditional_edges:
                condition_func = self.conditional_edges[current_node_name]
                next_node = condition_func(state)
                # If condition returns END or None, stop? 
                # For this simple engine, let's say returning None means stop or check standard edges.
                # Let's assume conditional edge takes precedence and defines the path.
                current_node_name = next_node
            
            # 2. Check if there's a standard edge
            elif current_node_name in self.edges:
                current_node_name = self.edges[current_node_name]
            
            # 3. No edge -> End of workflow
            else:
                current_node_name = None
        
        return {"state": state, "log": execution_log}
