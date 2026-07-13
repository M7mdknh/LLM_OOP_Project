# Stage 13: Pricing plan (held by models via aggregation in Stage 14)
class PricingPlan:
    def __init__(self, plan_name, price_per_1000_tokens):
        self.plan_name = plan_name
        self.price_per_1000_tokens = price_per_1000_tokens

    # Stage 13: cost = tokens / 1000 * price_per_1000_tokens
    def calculate_cost(self, tokens):
        cost =  tokens / 1000*self.price_per_1000_tokens

        return cost

