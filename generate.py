import argparse
import ollama
import os
from templates.controller import get_prompt as controller_prompt
from templates.entity import get_prompt as entity_prompt
from templates.service import get_prompt as service_prompt
from templates.repository import get_prompt as repository_prompt

GENERATORS = {
    "controller": (controller_prompt, "Controller.java"),
    "entity": (entity_prompt, ".java"),
    "service": (service_prompt, "Service.java"),
    "repository": (repository_prompt, "Repository.java")
}

def generate(entity_name: str, gen_type: str):
    if gen_type not in GENERATORS:
       print(f"❌ Unknown type: {gen_type}. Choose from: {', '.join(GENERATORS.keys())}")
       return

    prompt_fn, suffix = GENERATORS[gen_type]
    prompt = prompt_fn(entity_name)

    print(f"🤖 Generating {gen_type} for {entity_name}")

    response = ollama.chat(
        model = "codellama",
        messages = [
            {"role": "user", "content":prompt}
        ]
    )
    code = response["message"]["content"]

    # Save to output folder
    if not os.path.exists("output"):
        os.makedirs("output")
    filename = f"output/{entity_name}{suffix}"

    with open(filename, "w") as f:
        f.write(code)

    print(f"✅ Saved to {filename}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spring Boot AI Code Generator")
    parser.add_argument("entity", help="Entity name e.g. Product, Order, Customer")
    parser.add_argument("--type", required=True, choices=GENERATORS.keys(), help="Type to generate")
    args = parser.parse_args()

    generate(args.entity, args.type)