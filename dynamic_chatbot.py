import json
import random
import os

# Step 1: Load existing responses from file if available
if os.path.exists("responses.json"):
    with open("responses.json", "r") as f:
        responses = json.load(f)
else:
    responses = {
        "hello": ["Hi there!", "Hello!"],
        "bye": ["Goodbye!", "See you soon!"]
    }

print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()
    found_match = False

    for key in responses:
        if key in user_input:
            print("🤖 Chatbot:", random.choice(responses[key]))
            found_match = True
            if key == "bye":
                # Save responses to file before exiting
                with open("responses.json", "w") as f:
                    json.dump(responses, f, indent=4)
                print("🤖 Chatbot: I saved everything I learned. Bye!")
                exit()
            break

    if not found_match:
        print("🤖 Chatbot: I don't know how to respond to that.")
        choice = input("Do you want to teach me a reply? (yes/no): ").lower()
        if choice == "yes":
            new_reply = input("Enter the reply I should give: ")

            # Step 2: Store it correctly
            if user_input in responses:
                responses[user_input].append(new_reply)  # add to existing list
            else:
                responses[user_input] = [new_reply]  # create a new list

            # Step 3: Save to file immediately so it remembers even if you stop
            with open("responses.json", "w") as f:
                json.dump(responses, f, indent=4)

            print("🤖 Chatbot: Got it! I'll remember this next time.")
