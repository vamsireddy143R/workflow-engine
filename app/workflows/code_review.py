import random
from app.engine.graph import Graph
from app.tools.registry import register_tool

# --- Tools/Nodes specific to Code Review ---

def extract_functions(state):
    code = state.get("code", "")
    # Mock extraction logic
    functions = [line.strip() for line in code.split("\n") if "def " in line]
    return {"functions": functions}

def check_complexity(state):
    functions = state.get("functions", [])
    # Mock complexity check
    complexities = {f: random.randint(1, 10) for f in functions}
    return {"complexities": complexities}

def detect_issues(state):
    complexities = state.get("complexities", {})
    issues = []
    for func, score in complexities.items():
        if score > 5:
            issues.append(f"{func} is too complex (score: {score})")
    
    # Randomly add other issues
    if random.random() > 0.7:
        issues.append("Missing docstrings in some functions")
        
    return {"issues": issues}

def suggest_improvements(state):
    issues = state.get("issues", [])
    suggestions = []
    for issue in issues:
        if "complex" in issue:
            suggestions.append(f"Refactor {issue.split()[0]} to be smaller")
        elif "docstrings" in issue:
            suggestions.append("Add docstrings")
    
    # Calculate a quality score
    # Start at 100, deduct for issues
    current_score = state.get("quality_score", 50) # start low to force loop
    
    # Simulation: applying suggestions improves score
    improvement = len(suggestions) * 10 
    if len(suggestions) == 0:
        improvement = 20 # Bonus if clean

    new_score = min(100, current_score + improvement)
    
    return {"suggestions": suggestions, "quality_score": new_score}

# --- Graph Definition ---

def create_code_review_workflow() -> Graph:
    workflow = Graph()
    
    workflow.add_node("extract", extract_functions)
    workflow.add_node("check_complexity", check_complexity)
    workflow.add_node("detect_issues", detect_issues)
    workflow.add_node("suggest", suggest_improvements)
    
    workflow.set_entry_point("extract")
    
    workflow.add_edge("extract", "check_complexity")
    workflow.add_edge("check_complexity", "detect_issues")
    workflow.add_edge("detect_issues", "suggest")
    
    # Loop logic: if score < 80, go back to detect_issues (simulating re-check or refinement)
    # Actually, for a real loop it should probably modify code. 
    # Since we don't modify code, we'll just simulate score improving each loop 
    # and maybe go back to 'detect_issues' to see if things cleared up.
    
    def check_quality(state):
        score = state.get("quality_score", 0)
        iteration = state.get("iteration", 0)
        
        # Safety break to prevent infinite loops in mock
        state["iteration"] = iteration + 1
        if iteration > 3: 
             return None # End
             
        if score >= 90:
            return None # End workflow
        else:
            return "detect_issues" # Loop back
            
    workflow.add_conditional_edge("suggest", check_quality)
    
    return workflow
