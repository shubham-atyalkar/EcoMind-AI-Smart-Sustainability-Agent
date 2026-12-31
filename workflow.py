
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents import (
    problem_analysis_agent,
    research_agent,
    solution_planning_agent,
    impact_evaluation_agent,
    report_generation_agent
)


# ==========================================
# WORKFLOW STATE
# ==========================================

class SustainabilityState(TypedDict):
    problem: str
    analysis: str
    research: str
    plan: str
    impact: str
    report: str


# ==========================================
# NODE 1: PROBLEM ANALYSIS
# ==========================================

def analysis_node(state: SustainabilityState):

    result = problem_analysis_agent(state["problem"])

    return {"analysis": result}


# ==========================================
# NODE 2: RESEARCH
# ==========================================

def research_node(state: SustainabilityState):

    result = research_agent(
        state["problem"],
        state["analysis"]
    )

    return {"research": result}


# ==========================================
# NODE 3: SOLUTION PLANNING
# ==========================================

def planning_node(state: SustainabilityState):

    result = solution_planning_agent(
        state["problem"],
        state["research"]
    )

    return {"plan": result}


# ==========================================
# NODE 4: IMPACT EVALUATION
# ==========================================

def impact_node(state: SustainabilityState):

    result = impact_evaluation_agent(
        state["problem"],
        state["research"],
        state["plan"]
    )

    return {"impact": result}


# ==========================================
# NODE 5: REPORT GENERATION
# ==========================================

def report_node(state: SustainabilityState):

    result = report_generation_agent(
        state["problem"],
        state["analysis"],
        state["research"],
        state["plan"],
        state["impact"]
    )

    return {"report": result}


# ==========================================
# BUILD LANGGRAPH WORKFLOW
# ==========================================

workflow = StateGraph(SustainabilityState)

workflow.add_node("analysis", analysis_node)
workflow.add_node("research", research_node)
workflow.add_node("planning", planning_node)
workflow.add_node("impact", impact_node)
workflow.add_node("report", report_node)


# Define execution sequence

workflow.add_edge(START, "analysis")
workflow.add_edge("analysis", "research")
workflow.add_edge("research", "planning")
workflow.add_edge("planning", "impact")
workflow.add_edge("impact", "report")
workflow.add_edge("report", END)


# Compile workflow

app = workflow.compile()


# ==========================================
# WORKFLOW READY
# ==========================================


if __name__ == "__main__":

    test_problem = """
    Our college generates too much plastic waste
    and consumes excessive electricity.
    """

    print("\nStarting EcoMind AI Workflow...\n")

    result = app.invoke({
        "problem": test_problem,
        "analysis": "",
        "research": "",
        "plan": "",
        "impact": "",
        "report": ""
    })

    print("\n========== FINAL SUSTAINABILITY REPORT ==========\n")
    print(result["report"])

    print("\n========== WORKFLOW COMPLETED SUCCESSFULLY ==========")

