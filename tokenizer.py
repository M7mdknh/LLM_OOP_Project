# Stage 11: Tokenizer class (used via composition in Stage 12)
class Tokenizer:
    def __init__(self):
        pass

    # Stage 11: Count tokens - every word counts as one token
    def count_tokens(self, text):
        list_of_words = text.split(" ")
        tokens_num = len(list_of_words)

        return tokens_num
    
