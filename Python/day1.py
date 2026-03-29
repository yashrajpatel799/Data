from google.adk.agents import LlmAgent

agent = LlmAgent(
    name="my_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config,  # Apply retry config here
    ),
    instruction="You are a helpful assistant.",
)

print("✅ Agent created with automatic retry on HTTP errors")