from abc import ABC, abstractmethod
from tokenizer import Tokenizer
from exceptions import InvalidPromptError
from model_types import ModelType
import hashlib


# Stage 16: Multiple Inheritance - mixin that adds logging behavior
class LoggingMixin:
    def log(self, message):
        print(f" [LOG] {message}")



# Stage 1 & 10: Base class, made abstract with ABC (Stage 10: Abstraction)
class LanguageModel(ABC):
    # Stage 3: Class attribute counting all created models
    total_models = 0

    # Stage 2: Constructor storing instance attributes
    def __init__(self, model_name, provider, max_tokens, temperature, pricing_plan=None, model_type=ModelType.CHAT):
        self.model_name = model_name
        self.provider = provider
        self.max_tokens = max_tokens
        self.temperature = temperature
        LanguageModel.total_models += 1
        # Stage 12: Composition - the model owns a Tokenizer object
        self.tokenizer = Tokenizer()
        # Stage 14: Aggregation - the model holds a PricingPlan object
        self.pricing_plan = pricing_plan
        # Stage 20: Private attribute exposed read-only via @property
        self.__is_active = True
        self.model_type = model_type

    # Stage 20: Getter controlling access to the private __is_active attribute
    @property
    def is_active(self):
        return self.__is_active

    
    # Stage 17: Prompt validation raising a custom exception
    def validate_prompt(self, prompt):
        if not isinstance(prompt, str):
            raise InvalidPromptError("Prompt must be of type str.")
        if prompt.strip() == "":
            raise InvalidPromptError("Prompt cannot be empty.")



    # Stage 6: Encapsulation - temperature via @property getter/setter
    @property
    def temperature(self):
        return self.__temperature

    @temperature.setter
    def temperature(self, value):
        if value < 0.0 or value > 2.0:
            print("Temperature must be between 0 and 2.")
        else:
            self.__temperature = value

    # Stage 10: Abstract method - each child must implement it
    @abstractmethod
    def generate_response(self, res):
        intro = "Basic-LLM response to:"
        tokens = self.tokenizer.count_tokens(res)
        return f"{intro}{res}\n Input tokens: {tokens}"

    # Stage 14: Uses the aggregated PricingPlan to price a request
    def calculate_request_cost(self, prompt):
        tokens = self.tokenizer.count_tokens(prompt)

        if self.pricing_plan is not None:
            cost = self.pricing_plan.calculate_cost(tokens)
            print(f"Final Cost: ${cost}")
            return cost
        else:
            print("No pricing plan assigned to this model.")
            return 0.0


    # Stage 2: Display all model information
    def display_info(self):
        print(f"Model Name: {self.model_name}")
        print(f"Provider: {self.provider}")
        print(f"Maximum Tokens: {self.max_tokens}")
        print(f"Temperature: {self.temperature}")

    def get_total_models_count(self):
        return LanguageModel.total_models

    # Stage 4: Class method returning the total number of created models
    @classmethod
    def get_total_models(cls):
        return cls.total_models

    # Stage 5: Static method validating a temperature value
    @staticmethod
    def validate_temperature(temperature_value):
        if temperature_value < 0.0 or temperature_value > 2.0:
            return False
        else:
            return True


    # Stage 15: Magic methods
    def __str__(self):
        return f"{self.model_name} by {self.provider}"

    def __repr__(self):
        return f"{self.__class__.__name__}(model_name='{self.model_name}', provider='{self.provider}')"

    def __len__(self):
        return self.max_tokens

    def __eq__(self, other):
        if not isinstance(other, LanguageModel):
            return False
        return self.model_name == other.model_name and self.provider == other.provider


# Stage 7 & 16: Child class - inherits LanguageModel and LoggingMixin (multiple inheritance)
class GPTModel(LanguageModel, LoggingMixin):
    def __init__(self, model_name, provider, max_tokens, temperature, api_key, pricing_plan=None):
        # Stage 7: Use super() to call the parent constructor
        super().__init__(model_name, provider, max_tokens, temperature, pricing_plan)
        self.api_key = api_key

    # Stage 8: Method overriding
    def generate_response(self, res):
        # Stage 17: Validate the prompt before generating a response
        self.validate_prompt(res)
        # Stage 16: Log before sending the request
        self.log(f"Sending request to {self.model_name}")

        intro = "GPT API response to: "
        tokens = self.tokenizer.count_tokens(res)
        return f"{intro}{res}\n Input tokens: {tokens}"


# Stage 7: Child class with its own extra attributes
class LlamaModel(LanguageModel):
    def __init__(self, model_name, provider, max_tokens, temperature, model_path, quantization, pricing_plan=None):
        # Stage 7: Use super() to call the parent constructor
        super().__init__(model_name, provider, max_tokens, temperature, pricing_plan)
        self.model_path = model_path
        self.quantization = quantization

    # Stage 8: Method overriding
    def generate_response(self, res):
        # Stage 17: Validate the prompt before generating a response
        self.validate_prompt(res)
        intro = "Local Llama response to: "
        tokens = self.tokenizer.count_tokens(res)
        return f"{intro}{res}\n Input tokens: {tokens}"


# Optional Challenge: Embedding model returning a vector instead of text
class EmbeddingModel(LanguageModel):
    def __init__(self, model_name, provider, max_tokens, temperature, pricing_plan=None, model_type=ModelType.EMBEDDING, dimensions=20):
        super().__init__(model_name, provider, max_tokens, temperature, pricing_plan, model_type)
        self.dimensions = dimensions


    def generate_response(self, res):
        self.validate_prompt(res) 
        
        vector = []
        for i in range(self.dimensions):
            unique_seed = f"{res}_{i}".encode('utf-8')
            
            hash_hex = hashlib.sha256(unique_seed).hexdigest()
            
            hash_int = int(hash_hex[:6], 16)
            
            normalized_value = (hash_int % 100) / 100.0
            vector.append(round(normalized_value, 2))
            
        return vector





# Stage 9: Polymorphism demo - same method name, different behavior per class.
# Guarded so it only runs when models.py is executed directly, not on import.
if __name__ == "__main__":
    gpt = GPTModel("GPT-Model", "OpenAI", 4096, 0.7, "secret-key")
    llama = LlamaModel("Llama-Model", "Local", 8192, 0.5, "/models/llama", "4-bit")

    models = [gpt, llama]
    for model in models:
        print(model.generate_response("Explain OOP"))


