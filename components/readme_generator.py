from jinja2 import Environment, FileSystemLoader
import os

def generate_readme(data: dict) -> str:
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("readme_template.md.j2")

    output = template.render(**data)
    return output
