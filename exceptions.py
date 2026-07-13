# Stage 17: Custom exception inheriting from Exception
class InvalidPromptError(Exception):
    """Custom exception raised when a prompt fails validation checks."""
    pass