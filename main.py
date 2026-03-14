import anthropic
import os

# Ensure you have your API key set
api_key = os.getenv('ANTHROPIC_API_KEY')
if not api_key:
    raise ValueError("Please set your ANTHROPIC_API_KEY environment variable")

# Create client with beta features
client = anthropic.Client(
    api_key=api_key,
    default_headers={"anthropic-beta": "computer-use-2024-10-22"}
)

# Simple test message using the bash tool
def test_bash():
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        tools=[{
            "type": "bash_20241022",
            "name": "bash"
        }],
        messages=[{
            "role": "user",
            "content": "What files are in the current directory?"
        }]
    )
    return message

# Run test
try:
    print("Testing bash tool...")
    bash_result = test_bash()
    print("Bash tool response:", bash_result)
    
except Exception as e:
    print(f"An error occurred: {e}")