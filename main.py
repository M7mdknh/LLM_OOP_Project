# 1. Import all modules created across the stages
from models import GPTModel, LlamaModel, EmbeddingModel
from pricing import PricingPlan
from conversation import Conversation
from manager import ModelManager
from model_types import ModelType
from exceptions import InvalidPromptError

def main():
    print("==================================================")
    print("       LLM OOP SYSTEM INITIALIZATION             ")
    print("==================================================\n")

    # ---------------------------------------------------------
    # STAGE 13 & 14: Setup Pricing Plans and Aggregation
    # ---------------------------------------------------------
    standard_pricing = PricingPlan(plan_name="Standard GPT", price_per_1000_tokens=0.02)
    local_pricing = PricingPlan(plan_name="Free Tier", price_per_1000_tokens=0.00)

    # ---------------------------------------------------------
    # STAGE 19 & 20: Initialize Model Manager and Register Models
    # ---------------------------------------------------------
    manager = ModelManager()

    # Create our model instances
    # GPT Model (Uses Multiple Inheritance Mixin from Stage 16)
    gpt_model = GPTModel(
        model_name="gpt-4o", 
        provider="OpenAI", 
        max_tokens=4096, 
        temperature=0.7, 
        api_key="sk-proj-1234567890",
        pricing_plan=standard_pricing
    )

    # Llama Model (Standard Single Inheritance)
    llama_model = LlamaModel(
        model_name="llama-3-8b", 
        provider="Meta", 
        max_tokens=8192, 
        temperature=0.5, 
        model_path="/models/llama3", 
        quantization="4-bit",
        pricing_plan=local_pricing
    )

    # Embedding Model (Configured here for 20 dimensions!)
    embedding_model = EmbeddingModel(
        model_name="text-embedding-3", 
        provider="OpenAI", 
        max_tokens=2048, 
        temperature=0.0,
        pricing_plan=standard_pricing,
        dimensions=20  # Dynamically scales to 20 dimensions
    )

    # Add all models to the central registry manager
    manager.add_model(gpt_model)
    manager.add_model(llama_model)
    manager.add_model(embedding_model)

    print("--- Current Registered Models inside Manager ---")
    manager.list_models()
    print("------------------------------------------------\n")

    # ---------------------------------------------------------
    # STAGE 15: Verify Magic Methods
    # ---------------------------------------------------------
    print("--- Testing Stage 15 Magic Methods ---")
    print(f"__str__ representation: {gpt_model}")
    print(f"__repr__ developer view: {repr(gpt_model)}")
    print(f"__len__ check (max_tokens): {len(gpt_model)} tokens")
    print(f"Is gpt-4o equal to llama-3-8b? (== check): {gpt_model == llama_model}\n")

    # ---------------------------------------------------------
    # STAGE 20 & OPTIONAL CHALLENGE: Smart Model Routing
    # ---------------------------------------------------------
    print("--- Routing Requests via Model Manager ---")
    # Route for a heavy Chat workload
    selected_chat = manager.select_model(provider="Meta", required_tokens=5000, target_type=ModelType.CHAT)
    print(f"Selected Chat Model: {selected_chat}")

    # Route specifically for an Embedding Model workload
    selected_embed = manager.select_model(provider="OpenAI", required_tokens=1000, target_type=ModelType.EMBEDDING)
    print(f"Selected Embedding Model: {selected_embed}\n")

    # ---------------------------------------------------------
    # DYNAMIC TRANSLATION: Testing the 20-Dimension Embedding
    # ---------------------------------------------------------
    if selected_embed:
        print("--- Testing Dynamic 20-Dimension Embedding Vector Output ---")
        prompt_1 = "Hello world"
        prompt_2 = "Object oriented programming rules"
        
        vector_1 = selected_embed.generate_response(prompt_1)
        vector_2 = selected_embed.generate_response(prompt_2)
        
        print(f"Vector for '{prompt_1}' (Length: {len(vector_1)}):\n{vector_1}")
        print(f"Vector for '{prompt_2}' (Length: {len(vector_2)}):\n{vector_2}\n")

    # ---------------------------------------------------------
    # STAGE 18: Running a Stateful Conversation Session
    # ---------------------------------------------------------
    print("--- Starting a Chat Session (Stage 18) ---")
    chat_session = Conversation(conversation_id="conv_8831", model=gpt_model)
    
    # Send messages through the session manager tracking system
    chat_session.send_message("What is encapsulation?")
    chat_session.send_message("Can you give me a code example?")
    
    # Display historical transcript log output
    chat_session.display_history()

    # ---------------------------------------------------------
    # STAGE 17: Handling Custom Exception Validations
    # ---------------------------------------------------------
    print("--- Triggering Stage 17 Error Validation Safely ---")
    try:
        # Intentionally sending a blank space prompt to test validation
        gpt_model.generate_response("   ")
    except InvalidPromptError as error:
        print(f" Caught expected exception! Error details: {error}")
    
    print("\n==================================================")
    print("       ALL SYSTEM TESTS EXECUTED SUCCESSFULLY     ")
    print("==================================================")

if __name__ == "__main__":
    main()