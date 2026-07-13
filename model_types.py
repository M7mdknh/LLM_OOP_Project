from enum import Enum


# Optional Challenge: Enum distinguishing chat vs embedding models
class ModelType(Enum):
    CHAT = "chat"
    EMBEDDING = "embedding"