import sqlite3
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph.message import add_messages

# ✅ Load environment variables (make sure your .env contains GOOGLE_API_KEY)
load_dotenv()

# ---------------------- Database Setup ----------------------
conn = sqlite3.connect("chat_memory.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT,
    content TEXT
)
""")
conn.commit()

def save_to_db(role: str, content: str):
    cursor.execute("INSERT INTO chat_history (role, content) VALUES (?, ?)", (role, content))
    conn.commit()

def load_history():
    cursor.execute("SELECT role, content FROM chat_history")
    rows = cursor.fetchall()
    messages = []
    for role, content in rows:
        if role == "user":
            messages.append(HumanMessage(content=content))
        elif role == "assistant":
            messages.append(AIMessage(content=content))
    return messages

# ---------------------- Chatbot State ----------------------
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# Initialize Gemini model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

# Chat node function
def chat_node(state: ChatState):
    messages = state["messages"]
    response = llm.invoke(messages)

    # Save both user and assistant messages to DB
    last_user_message = [m for m in messages if isinstance(m, HumanMessage)][-1]
    save_to_db("user", last_user_message.content)
    save_to_db("assistant", response.content)

    return {"messages": [response]}

# ---------------------- Build Workflow ----------------------
graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)
chatbot = graph.compile()

# ---------------------- Conversation Loop ----------------------
print("🤖 Hello! I am your Gemini assistant. Type 'exit', 'bye', or 'quit' to stop.\n")

# Load past memory from DB
history_messages = load_history()

while True:
    user_input = input("👤 You: ")
    if user_input.lower() in ["exit", "bye", "quit"]:
        print("👋 Goodbye!")
        break

    # Add user input to messages
    history_messages.append(HumanMessage(content=user_input))

    # Run chatbot
    state = {"messages": history_messages}
    response = chatbot.invoke(state)
    assistant_reply = response["messages"][-1].content

    # Show response
    print("🤖:", assistant_reply)

    # Update memory
    history_messages.append(response["messages"][-1])
