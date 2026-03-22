import argparse
import json
import sys

# Sample tool registry - in a real implementation, this would be loaded from a file
TOOL_REGISTRY = {
    "convert currency": ["currency_converter", "exchange_rate_api"],
    "run code": ["code_executor", "sandbox_runner"],
    "send email": ["smtp_client", "email_service"],
    "parse document": ["pdf_parser", "docx_parser"],
    "analyze data": ["pandas_analyzer", "numpy_processor"],
}

def select_tools(task_description, top_n=3, registry_file=None):
    """Select the best-fit tools for a given task description."""
    # In a real implementation, this would use NLP to match task description to tools
    # For this example, we'll use simple keyword matching
    best_matches = []

    # Normalize task description
    task_lower = task_description.lower()

    # Find matching tools
    for task_keyword, tools in TOOL_REGISTRY.items():
        if task_keyword in task_lower:
            best_matches.extend(tools)

    # If no matches found, try more general matching
    if not best_matches:
        for task_keyword, tools in TOOL_REGISTRY.items():
            keywords = task_keyword.split()
            if any(keyword in task_lower for keyword in keywords):
                best_matches.extend(tools)

    # Remove duplicates and limit to top_n
    unique_matches = list(set(best_matches))
    return unique_matches[:top_n]

def main():
    parser = argparse.ArgumentParser(description='Tool-Selection Assistant')
    parser.add_argument('task', nargs='?', default='', help='Task description')
    parser.add_argument('--json', action='store_true', help='Output in JSON format')
    parser.add_argument('--top', type=int, default=3, help='Number of top tools to return')
    parser.add_argument('--registry', help='Custom registry file')
    parser.add_argument('--list-tools', action='store_true', help='List all available tools')

    args = parser.parse_args()

    if args.list_tools:
        print("Available tools:")
        for task, tools in TOOL_REGISTRY.items():
            print(f"  {task}: {', '.join(tools)}")
        return

    if not args.task:
        parser.error('Task description is required')

    selected_tools = select_tools(args.task, args.top)

    if args.json:
        result = {
            "task": args.task,
            "selected_tools": selected_tools,
            "registry_used": args.registry or "default"
        }
        print(json.dumps(result, indent=2))
    else:
        print(f"For task: '{args.task}'")
        print("Recommended tools:")
        for tool in selected_tools:
            print(f"  - {tool}")

if __name__ == "__main__":
    main()