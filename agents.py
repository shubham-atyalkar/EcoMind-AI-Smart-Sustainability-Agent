from langchain_google_genai import ChatGoogleGenerativeAI
from config import GOOGLE_API_KEY


# ==========================================
# GEMINI AI MODEL CONFIGURATION
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GOOGLE_API_KEY
)


import time
from httpx2 import ReadError, ConnectError

def generate_response(prompt):
    """Generate a text response using Gemini AI with automatic retries."""

    max_retries = 3

    for attempt in range(max_retries):
        try:
            response = llm.invoke(prompt)
            content = response.content

            if isinstance(content, str):
                return content

            if isinstance(content, list):
                text_parts = []

                for item in content:
                    if isinstance(item, dict) and item.get("type") == "text":
                        text_parts.append(item.get("text", ""))

                return "\n".join(text_parts)

            return str(content)

        except (ReadError, ConnectError) as e:
            print(f"Connection error. Retry {attempt + 1}/{max_retries}")

            if attempt == max_retries - 1:
                raise

            time.sleep(5 * (attempt + 1))

# ==========================================
# AGENT 1: PROBLEM ANALYSIS AGENT
# ==========================================

def problem_analysis_agent(problem):

    prompt = f"""
    You are the Problem Analysis Agent of EcoMind AI,
    a Smart Sustainability Agent.

    Analyze the following sustainability problem:

    {problem}

    Provide the analysis using these sections:

    1. Problem Summary
    2. Sustainability Category
    3. Relevant UN Sustainable Development Goals (SDGs)
    4. Major Causes
    5. Environmental and Social Impacts
    6. Priority Level (High, Medium, or Low)
    7. Reason for Priority

    Focus on waste reduction, energy conservation,
    environmental protection and sustainable communities.

    Be clear, practical and evidence-conscious.
    Do not invent statistics.
    """

    return generate_response(prompt)


# ==========================================
# AGENT 2: RESEARCH AGENT
# ==========================================

def research_agent(problem, analysis):

    prompt = f"""
    You are the Research Agent of EcoMind AI.

    Original Sustainability Problem:
    {problem}

    Problem Analysis:
    {analysis}

    Research and suggest 5 practical sustainability solutions.

    For each solution, include:

    1. Solution Name
    2. Description
    3. How It Works
    4. Required Resources
    5. Estimated Cost Level (Low, Medium, High)
    6. Feasibility for Colleges or Communities

    Prioritize affordable, realistic and environmentally
    responsible solutions.

    Do not invent research sources or statistics.
    """

    return generate_response(prompt)


# ==========================================
# AGENT 3: SOLUTION PLANNING AGENT
# ==========================================

def solution_planning_agent(problem, research):

    prompt = f"""
    You are the Solution Planning Agent of EcoMind AI.

    Sustainability Problem:
    {problem}

    Research and Suggested Solutions:
    {research}

    Create a practical implementation plan.

    Include these sections:

    1. Recommended Solution
    2. Implementation Steps
    3. Required Resources
    4. Responsible Teams or People
    5. Implementation Timeline
    6. Estimated Budget Category
    7. Key Performance Indicators (KPIs)
    8. Monitoring and Maintenance Plan

    Make the plan realistic and suitable for
    colleges, offices or local communities.

    Use clear and actionable steps.
    """

    return generate_response(prompt)


# ==========================================
# AGENT 4: IMPACT EVALUATION AGENT
# ==========================================

def impact_evaluation_agent(problem, research, plan):

    prompt = f"""
    You are the Impact Evaluation Agent of EcoMind AI.

    Sustainability Problem:
    {problem}

    Research Solutions:
    {research}

    Implementation Plan:
    {plan}

    Evaluate the expected impact of implementing
    the recommended sustainability plan.

    Include:

    1. Environmental Benefits
    2. Expected Waste Reduction
    3. Expected Energy Conservation
    4. Potential Carbon Emission Reduction
    5. Social and Community Benefits
    6. Long-term Sustainability Impact
    7. Suggested Impact Measurement Methods

    Explain expected outcomes qualitatively.
    If numerical estimates are unavailable, do not
    invent precise figures.

    Clearly distinguish expected benefits from
    measured real-world results.
    """

    return generate_response(prompt)


# ==========================================
# AGENT 5: REPORT GENERATION AGENT
# ==========================================

def report_generation_agent(problem, analysis, research, plan, impact):

    prompt = f"""
    You are the Report Generation Agent of EcoMind AI.

    Generate a professional Sustainability Action Report.

    ORIGINAL PROBLEM:
    {problem}

    PROBLEM ANALYSIS:
    {analysis}

    RESEARCH FINDINGS:
    {research}

    IMPLEMENTATION PLAN:
    {plan}

    IMPACT EVALUATION:
    {impact}

    Prepare the final report with these sections:

    1. Report Title
    2. Executive Summary
    3. Sustainability Problem
    4. Problem Analysis
    5. Relevant UN SDGs
    6. Recommended Solutions
    7. Implementation Roadmap
    8. Expected Environmental Impact
    9. Key Performance Indicators
    10. Final Recommendations

    Use professional language, clear headings
    and actionable recommendations.

    Do not add unsupported facts or statistics.
    """

    return generate_response(prompt)


# ==========================================
# ALL FIVE AGENTS CREATED SUCCESSFULLY
# ==========================================

if __name__ == "__main__":
    print("EcoMind AI - 5 AI Agents Loaded Successfully!")
