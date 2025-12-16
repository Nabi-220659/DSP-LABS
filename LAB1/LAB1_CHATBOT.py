import json
import sys
import os

class LearningBot:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.rules = self.load_data()
        
        # Sort keys by length to prioritize phrases over single words
        # (e.g. match "good morning" before "good")
        self.sorted_keys = sorted(self.rules.keys(), key=len, reverse=True)

    def load_data(self):
        """Loads data from JSON. Creates an empty one if missing."""
        if not os.path.exists(self.filename):
            print(f" Warning: '{self.filename}' not found. Starting with empty brain.")
            return {"bye": "Goodbye!"}

        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print(f"Error: '{self.filename}' is broken. Using empty brain.")
            return {}

    def save_data(self):
        """Writes the current rules back to the JSON file."""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.rules, f, indent=4)
        except Exception as e:
            print(f"Error saving memory: {e}")

    def get_response(self, user_input):
        """
        Returns the response if found, or None if unknown.
        """
        processed_input = user_input.lower().strip()

        # Iterate through known keywords
        for keyword in self.sorted_keys:
            if keyword in processed_input:
                return self.rules[keyword]
        
        return None

    def learn(self, user_input):
        """
        The learning process: Ask user for answer -> Save to JSON.
        """
        print("🤖 ChatBot: I don't know how to respond to that.")
        new_answer = input("🤖 ChatBot: How should I reply? (or type 'skip'): ")

        if new_answer.lower().strip() == 'skip':
            print("🤖 ChatBot: Okay, skipping.")
            return

        # 1. Update the internal memory (RAM)
        # We use the raw input as the key, but lowercased
        clean_key = user_input.lower().strip()
        self.rules[clean_key] = new_answer
        
        # 2. Re-sort keys so the new phrase is prioritized correctly
        self.sorted_keys = sorted(self.rules.keys(), key=len, reverse=True)

        # 3. Save to the file (Hard Disk)
        self.save_data()
        print("✅ ChatBot: Thanks! I have learned this for next time.")

    def run(self):
        print("---" * 20)
        print("🤖 ChatBot: Welcome! I'm a simple keyword-matching chatbot.")
        print("🤖 ChatBot: Type 'bye' or 'exit' to exit the conversation.")
        print("🤖 ChatBot: Try asking about a 'hobby', a 'joke', or how I am. You can also ask 'what can you talk about' for a list!")
        print("🤖 TO know what i can do Enter'help'")
        print("---" * 20)

        while True:
            try:
                user_input = input("👤 You: ")
                
                # Skip empty inputs
                if not user_input.strip():
                    continue

                # Exit Check
                if user_input.lower().strip() in ['bye', 'exit']:
                    print(f"🤖 ChatBot: {self.rules.get('bye', 'Goodbye!')}")
                    break

                # Get Response
                response = self.get_response(user_input)

                if response:
                    # Case A: We know the answer
                    print(f"🤖 ChatBot: {response}")
                else:
                    # Case B: We DON'T know -> Learn it
                    self.learn(user_input)

            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    bot = LearningBot("data.json")
    bot.run()