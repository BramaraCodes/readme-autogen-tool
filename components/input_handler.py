# input_handler → gathers & validates data
from typing import Dict, Any

def get_user_inputs() -> Dict[str, Any]:
    """
    Collect user inputs from the terminal (for CLI mode).
    The UI version will directly pass a dictionary instead.
    """
    print("🔧 Please enter the following details:")

    project_name = input("Project Name: ").strip()
    description = input("Short Description: ").strip()
    author = input("Author Name: ").strip()
    tech_stack = input("Tech Stack (comma-separated): ").strip()
    installation = input("Installation Steps: ").strip()
    usage = input("Usage Instructions: ").strip()
    license_type = input("License (e.g., MIT, Apache 2.0): ").strip()

    return {
        "project_name": project_name,
        "description": description,
        "author": author,
        "tech_stack": [t.strip() for t in tech_stack.split(",") if t.strip()],
        "installation": installation,
        "usage": usage,
        "license": license_type
    }


def validate_inputs(data: Dict[str, Any]) -> bool:
    """
    Basic validation for required fields.
    Returns True if all required fields are present.
    """
    required_fields = ["project_name", "description"]

    for field in required_fields:
        if not data.get(field):
            print(f"❌ Missing required field: {field}")
            return False

    return True