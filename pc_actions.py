import re
import subprocess
import webbrowser
import pyautogui

APP_MAP = {
    "whatsapp": r"explorer shell:AppsFolder\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "browser": "https://github.com",
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "calc": "calc.exe",
}

def _extract_open_target(text: str) -> str | None:
    cleaned = text.strip().lower()
    match = re.match(r"^(?:please\s+)?(?:open|launch|start)\s+(.+)$", cleaned)
    return match.group(1).strip() if match else None

def _launch_target(arg: str) -> str:
    target = APP_MAP.get(arg, arg)
    if target.startswith(("http://", "https://")):
        webbrowser.open(target)
    elif "." in arg and " " not in arg and not arg.endswith(".exe"):
        webbrowser.open(f"https://{arg}")
    else:
        subprocess.Popen(target, shell=True)
    return f"Opened PC target: {arg}"

def execute_pc_action(cmd_type: str, payload: dict) -> str:
    arg = str(payload.get("arg", "")).lower().strip()
    prompt = str(payload.get("prompt", "")).strip()

    if cmd_type == "open_app":
        return _launch_target(arg)
    if cmd_type == "ai_chat" and prompt:
        target_name = _extract_open_target(prompt)
        if target_name:
            return _launch_target(target_name)
        return f"Received chat prompt: '{prompt}' (connect LLM API in pc_actions.py for full replies)."
    if cmd_type == "screenshot":
        snap = pyautogui.screenshot()
        snap.save("pc_screen.png")
        return "Saved PC screenshot as pc_screen.png"
    if cmd_type in ("wake_unlock", "lock_device"):
        return f"PC session {cmd_type} acknowledged (configure Windows session hook)."
    return f"PC handled {cmd_type}"
