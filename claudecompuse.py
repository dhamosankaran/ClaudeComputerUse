import anthropic
import os
import json

class ClaudeComputerAgent:
    def __init__(self):
        # Initialize the client with API key and beta header
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            raise ValueError("Please set your ANTHROPIC_API_KEY environment variable")
            
        self.client = anthropic.Client(
            api_key=api_key,
            default_headers={"anthropic-beta": "computer-use-2024-10-22"}
        )
        
        self.tools = [
            {
                "type": "computer_20241022",
                "name": "computer",
                "display_width_px": 1024,
                "display_height_px": 768,
                "display_number": 1
            },
            {
                "type": "bash_20241022",
                "name": "bash"
            },
            {
                "type": "text_editor_20241022",
                "name": "str_replace_editor"
            }
        ]

    def execute_tool(self, tool_call):
        # For testing, return a dummy response
        tool_name = tool_call["name"]
        tool_args = tool_call["parameters"] if "parameters" in tool_call else {}
        
        return {
            "type": "tool_result",
            "output": f"Executed {tool_name} with arguments {json.dumps(tool_args)}"
        }

    def run_task(self, task):
        messages = [{"role": "user", "content": task}]
        
        while True:
            try:
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=1024,
                    tools=self.tools,
                    messages=messages
                )

                # Print the response for debugging
                print(f"Response: {response}")

                if not hasattr(response, 'tool_calls') or not response.tool_calls:
                    print("Task completed:", response.content)
                    break

                # Handle tool use
                tool_result = self.execute_tool(response.tool_calls[0])
                messages.append({
                    "role": "assistant",
                    "content": response.content,
                })
                messages.append({
                    "role": "user",
                    "content": json.dumps(tool_result)
                })

            except Exception as e:
                print(f"Error during task execution: {e}")
                break

def main():
    # Simple test first
    try:
        print("Initializing Claude Computer Agent...")
        agent = ClaudeComputerAgent()
        
        print("Starting simple test task...")
        agent.run_task("Create a new text file called hello.txt with the content 'Hello, World!'")
        
    except Exception as e:
        print(f"Error in main: {e}")

if __name__ == "__main__":
    main()