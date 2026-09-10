import os

ENV_FILE = os.path.join(os.path.dirname(__file__), "..", ".env")

template = """\
# LLM Provider: "gemini" or "ollama"
LLM_PROVIDER=ollama

# Gemini API key (required only if LLM_PROVIDER=gemini)
GEMINI_API_KEY=
"""

def main():
    env_path = os.path.abspath(ENV_FILE)

    if os.path.exists(env_path):
        print(f".env already exists at {env_path}")
        overwrite = input("Overwrite? (y/N): ").strip().lower()
        if overwrite != "y":
            print("Aborted.")
            return

    with open(env_path, "w") as f:
        f.write(template)

    print(f".env created at {env_path}")
    print("Edit it and set your GEMINI_API_KEY if using Gemini.")

if __name__ == "__main__":
    main()
