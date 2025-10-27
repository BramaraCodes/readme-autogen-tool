from jinja2 import Environment, FileSystemLoader

# 1. Point Jinja2 to your templates folder
env = Environment(loader=FileSystemLoader("templates"))

# 2. Load your specific template
template = env.get_template("readme_template.md.j2")

# 3. Define dynamic data to fill in
data = {
    "project_name": "My Awesome Project",
    "description": "This is a Python-based tool that generates README files.",
    "features": ["Fast", "Customizable", "AI-driven"]
}

# 4. Render the final text
output = template.render(data)

# 5. Write it to README.md
with open("README.md", "w") as f:
    f.write(output)

print("✅ README generated successfully!")