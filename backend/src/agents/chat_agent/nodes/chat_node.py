from src.agents.chat_agent.states.chat_agent_state import ChatAgentState
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from tools.date_time import get_current_date_and_time
from tools.web_search import search_the_web
import os
from dotenv import load_dotenv
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains.retrieval import create_retrieval_chain
from rag.storage.vector_store import vector_store
load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

template = """
Answer the following questions based on the provided contexts.
Think step by step before providing a detailed answer
<context>
{context}
</context>
Question: {input}
Message History:
{message_history}
"""





def chat(state: ChatAgentState) -> ChatAgentState:
    """
    """
    prompt_template = ChatPromptTemplate.from_template(template=template)

    model = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=GROQ_API_KEY
    )

    document_chain = create_stuff_documents_chain(model,prompt_template)
    retriever = vector_store.as_retriever()
    retrieval_chain = create_retrieval_chain(retriever,document_chain)
    model = model.bind_tools([
        get_current_date_and_time,
        search_the_web
    ])


    answer = retrieval_chain.invoke({
        "input":"Leadership and commitment",
        # "message_history": state["messages"]
    })

    return {"messages":[answer]}
    # chain = prompt_template | model
    # answer = chain.invoke({
    #     "message_history": state["messages"]
    # })

    # return {"messages":[answer]}
