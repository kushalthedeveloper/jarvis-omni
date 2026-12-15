import subprocess
import webbrowser
import pyautogui

APP_MAP = {
    "whatsapp": r"explorer shell:AppsFolder\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
    "youtube": "https://www.youtube.com",
    "browser": "https://github.com",
}

def execute_pc_action(cmd_type: str, payload: dict) -> str:
    arg = str(payload.get("arg", "")).lower().strip()
    if cmd_type == "open_app":
        target = APP_MAP.get(arg, arg)
        if target.startswith(("http://", "https://")):
            webbrowser.open(target)
        else:
            subprocess.Popen(target, shell=True)
        return f"Opened PC target: {arg}"
    if cmd_type == "screenshot":
        snap = pyautogui.screenshot()
        snap.save("pc_screen.png")
        return "Saved PC screenshot as pc_screen.png"
    if cmd_type in ("wake_unlock", "lock_device"):
        return f"PC session {cmd_type} acknowledged (configure Windows session hook)."
    return f"PC handled {cmd_type}"
