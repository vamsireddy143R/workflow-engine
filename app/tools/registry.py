from typing import Dict, Any, Callable

# A simple registry to hold available tools functions
# Tools are just python functions that return a dict or value
TOOL_REGISTRY: Dict[str, Callable] = {}

def register_tool(name: str):
    """Decorator to register a tool."""
    def decorator(func):
        TOOL_REGISTRY[name] = func
        return func
    return decorator

def get_tool(name: str):
    return TOOL_REGISTRY.get(name)
