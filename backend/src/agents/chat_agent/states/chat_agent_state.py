from typing import TypedDict, Annotated
from langchain.messages import AnyMessage
import operator


class ChatAgentState(TypedDict):
    """
    Managing state for chatAgent
    """
    messages:Annotated[list[AnyMessage], operator.add]
    

