from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model=ChatMistralAI(model='mistral-medium-latest')

print("--------------Welcome to the Chatbot!--------------")
print("\n Type 0 to exit.")

print("Press 1 if you want the chatbot behave like Normal Chatbot")
print("Press 2 if you want the chatbot behave like a Developer")
print("Press 3 if you want the chatbot behave like a Teacher")

user_choice=int(input("Select your chatbot behaviour: "))

if user_choice==1:
    mode="Behave Normally."

elif user_choice==2:
    mode="Behave like Developer."

elif user_choice==3:
    mode="Behave like Teacher"
else:
    print("Invalid Choice")
    exit()
    
print(f"you select {user_choice} Now I Will {mode}")
    
history=[
    SystemMessage(content=mode)
]


while True:
    user_input=input("You: ")
    if user_input=='0':
        break
    
    history.append(HumanMessage(content=user_input))
    
    response=model.invoke(history)
    history.append(AIMessage(content=response.content))

    print(response.content)


print("\n--------------Thank you for using the Chatbot!--------------\n")