class APIConfig:
    def __init__(self, api_key,model,max_tokens):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"

        # Create different configuration

dev_config = APIConfig("sk-dev-key", "gpt-3.5-turbo", 100)

        #Using All named arguments cleaner version
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

        # Access configuration values
print(dev_config.model)
print(prod_config.model)
print(prod_config.max_tokens)