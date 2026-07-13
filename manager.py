from model_types import ModelType


# Stage 19: Manages a collection of language models
class ModelManager:
    def __init__(self):
        # Stage 19: models starts as an empty dictionary
        self.models = {}

    def add_model(self, model):
        self.models[model.model_name] = model

    def remove_model(self, model_name):
        if model_name in self.models:
            del self.models[model_name]
        else:
           print(f"Model '{model_name}' not found in the manager.") 

    def get_model(self, model_name):
        return self.models.get(model_name, None)

    def list_models(self):
        for model_name in self.models:
            print (model_name)

    # Stage 20: Select a suitable active model by provider and capacity
    def select_model(self, provider, required_tokens, target_type=ModelType.CHAT):
        """
        Selects a model based on provider, capacity, active status, and specific model type.
        """
        for model in self.models.values():
            if (model.provider == provider and 
                model.max_tokens >= required_tokens and 
                model.is_active and 
                model.model_type == target_type): # Filters by chat vs embedding enum type
                return model
        
        print(f"No suitable active model found matching type: {target_type.name}")
        return None




