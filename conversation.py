from exceptions import InvalidPromptError


# Stage 18: Conversation holding a model and its message history
class Conversation:
    def __init__(self, conversation_id, model):
        # Stage 18: Core attributes for conversation tracking
        self.conversation_id = conversation_id
        self.model = model
        # The messages attribute starts as an empty list
        self.messages = []

    def send_message(self, prompt):
        """Receives a user message, calls the model, and tracks history."""
        # 1. Format and store the user message
        user_message = {
            "role": "user",
            "content": prompt
        }
        self.messages.append(user_message)

        # 2. Call the model to generate a response (handling potential errors)
        try:
            response = self.model.generate_response(prompt)
        except InvalidPromptError as error:
            # If the prompt is invalid, remove it from history and re-raise the error
            self.messages.pop()
            raise error

        # 3. Format and store the model response
        assistant_message = {
            "role": "assistant",
            "content": response
        }
        self.messages.append(assistant_message)
        
        return response

    def display_history(self):
        """Displays the full conversation history to the console."""
        print(f"\n--- Conversation History (ID: {self.conversation_id}) ---")
        for msg in self.messages:
            # Capitalize role names (e.g., User, Assistant) for clean display output
            role_label = msg["role"].capitalize()
            print(f"{role_label}: {msg['content']}\n")
        print("----------------────────────────────────────────")