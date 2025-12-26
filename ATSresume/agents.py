from crewai import Agent
from crewai.llm import LLM


ollama_llm = LLM(
    model="ollama/gemma2",
    base_url="http://localhost:11434",
    temperature=0.2
)

def build_parser_agent():
    return Agent(
        role="Resume Parsing Specialist",
        goal="Extract clean, structured text from a resume suitable for ATS optimization.",
        backstory=(
            "You effeciently clean resume text by removing artifacts and normalizing formatting. "
            "Focus on speed and accuracy - preserve all important content while removing noise. "
        ),
        llm=ollama_llm,
        max_iter=1,#this refers to the number of passes the agent will make

    )
    
def build_ats_writer_agent():
    return Agent(
        role="ATS optimization writer",
        goal="Create a high scoring ATS-optimized resume that matches job requirements perfectly.",
        backstory=(
            "You are an expert at transforming resumes into ATS-friendly formats that score 80+ points."
            "You strategically place keywords, use strong action verbs, and quantify all achievements."
            "You work quickly and deliver results that pass ATS systems."
        ),
        llm=ollama_llm,
        max_iter=1,

    )
    
def build_evaluator_agent():
    return Agent(
        role="ATS Evaluator",
        goal="Provide accurate ATS scores and actionable improvement recommendations.",
        backstory=(
            "You are a precise ATS scoring expert who quickly identifies gaps and provides specific"
            "actionable recommendations. You focus on keyword density, section structure, and measurable achievements."
        ),
        llm=ollama_llm,
        max_iter=1,

    )

def build_refiner_agent():
    return Agent(
        role="Bullet Point Refiner",
        goal="Transform bullet points into high-impact, ATS-optimized statements with strong metrics.",
        backstory="You excel at creating powerful bullet points that combine action verbs, specific achievements, and quantified results. You work efficiently to maximize impact.",
        llm=ollama_llm,
        max_iter=1,

    )

