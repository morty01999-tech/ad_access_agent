from google.adk.agents.llm_agent import Agent
from google.adk.models import Gemini
from .skills import root_agent_inst,planning_agent_inst


model_name=Gemini(model="gemma-4-31b-it")

planning_agent= Agent(
    model=model_name,
    name='root_agent',
    description='Act as planner to grant AD access',
    instruction=planning_agent_inst,
    )

root_agent = Agent(
    model=model_name,
    name='root_agent',
    description='You are the **IT & Identity Operations Orchestrator**. Your role is to manage enterprise workflows by connecting IT service requests (via ServiceNow) with identity lifecycle actions (via Saviyant/AD).',
    instruction=root_agent_inst,sub_agents=[planning_agent]
    )