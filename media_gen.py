import os

def generate_project_asset(payload: dict) -> str:
    prompt = payload.get("prompt", "starter_app")
    os.makedirs("generated_output", exist_ok=True)
    out_file = os.path.join("generated_output", "starter_index.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(f"<!DOCTYPE html><html><body><h1>{prompt}</h1></body></html>")
    return f"Generated starter output at {out_file}"
