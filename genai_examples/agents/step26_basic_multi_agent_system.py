from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    api_key=api_key,
    model="llama-3.3-70b-versatile",
    temperature=0
)

# Catalog Agent
def catalog_agent(question):
   prompt = f"""
You are a Catalog Agent

You answer:
- price issue.
- buyable issue.
- display issues.

Question: {question}
"""
   response = llm.invoke(prompt)
   return response.content


# Inventory Agent
def inventory_agent(question):
   prompt = f"""
You are an Inventory Agent

You answer:
- inventory issues
- stock issue

Question: {question}
"""
   response = llm.invoke(prompt)
   return response.content


# Supervisor Agent
def supervisor_agent(question):
   prompt = f"""
You are a Supervisor Agent

You have to decide which agent needs to call. Only these Agents.

Available Agents are: catalog_agent, inventory_agent

Return only: catalog_agent or inventory_agent

Question: {question}
"""
   response = llm.invoke(prompt)
   
   selected_agent = (
      response.content.strip()
   )

   if selected_agent == "catalog_agent":
        return catalog_agent(question)
   elif selected_agent == "inventory_agent":
        return inventory_agent(question)
   else:
        return "No suitable agent found."
      
question = input("Enter your question?")

final_response = supervisor_agent(
    question
)

print("\nFINAL RESPONSE:\n")
print(final_response)
