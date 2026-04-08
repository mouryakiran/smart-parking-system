import os
import re
from langchain_groq import ChatGroq
from langchain.agents import initialize_agent, Tool
from langchain.memory import ConversationBufferMemory

# API KEY
 os.environ["GROQ_API_KEY"] = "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"  # Replace with your actual key

#  LLM (latest working model)
llm = ChatGroq(model="llama-3.1-8b-instant")

# -------- TOOL 1: Parking Finder --------
def find_parking(location):
    location = location.lower()

    # Clean user input
    if "mall" in location:
        location = "mall"
    elif "hospital" in location:
        location = "hospital"
    elif "college" in location:
        location = "college"

    data = {
        "mall": {"slots": 5, "price": 40},
        "hospital": {"slots": 2, "price": 30},
        "college": {"slots": 10, "price": 20}
    }

    result = data.get(location)

    if result:
        return f"Available slots: {result['slots']}, Price per hour: ₹{result['price']}"
    else:
        return "No parking found"

parking_tool = Tool(
    name="Parking Finder",
    func=find_parking,
    description="Find parking availability and price for locations like mall, hospital, college"
)

# -------- TOOL 2: Cost Calculator --------
def calculate_cost(hours):
    # Extract numeric hours from text like "3 hours" or "2.5 hours"
    match = re.search(r'(\d+(?:\.\d+)?)', str(hours))

    if match:
        hours_value = float(match.group(1))
        total_cost = hours_value * 20
        if total_cost.is_integer():
            total_cost = int(total_cost)
        return f"Total cost: ₹{total_cost}"
    else:
        return "Invalid input"

cost_tool = Tool(
    name="Cost Calculator",
    func=calculate_cost,
    description="Calculate parking cost based on number of hours (accepts values like '3 hours' or '2.5 hours')"
)

#  Memory
memory = ConversationBufferMemory(memory_key="chat_history")

#  Agent
agent = initialize_agent(
    tools=[parking_tool, cost_tool],
    llm=llm,
    agent="conversational-react-description",
    memory=memory,
    verbose=False   # 🔥 cleaner output (no debug logs)
)

#  Run loop
print("Smart Parking AI is ready! (type 'exit' to stop)\n")

while True:
    query = input("You: ")

    if query.lower() == "exit":
        print("Goodbye 👋")
        break

    try:
        response = agent.run(query)
        print("AI:", response)
    except Exception as e:
        print("Error:", str(e))
