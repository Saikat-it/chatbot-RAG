from typing import Literal
from langgraph.graph import END
from src.agents.chat_agent.states.chat_agent_state import ChatAgentState

def should_continue(state: ChatAgentState) -> Literal["tool_executor_node", END]:
    """
    decide if we should continue the loop or stop based upon whether th LLM made a tool call
    """
    messages = state["messages"]
    last_message = messages[-1]

    #if the LLM makes a tool call , then perform an action
    if last_message.tool_calls:
        return "tool_executor_node"
    
    #Otherwise, we stop (reply to the user )
    return END