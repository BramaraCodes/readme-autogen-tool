#output_manager → saves & manages generated files

import os

def save_output(content: str, output_dir: str = "outputs", filename: str = "README.md") -> str:
    """
    Saves the generated README content to a markdown file.
    Returns the full file path for download or further use.
    """
    # Create folder if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Save file
    output_path = os.path.join(output_dir, filename)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ README saved successfully: {output_path}")
    return output_path