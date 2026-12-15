import subprocess

def run_phone_action(cmd_type: str, payload: dict) -> str:
    arg = str(payload.get("arg", "")).lower()
    if cmd_type == "open_app":
        pkg_map = {
            "whatsapp": "com.whatsapp",
            "youtube": "com.google.android.youtube",
        }
        pkg = pkg_map.get(arg, arg)
        subprocess.run(["monkey", "-p", pkg, "-c", "android.intent.category.LAUNCHER", "1"], check=False)
        return f"Launched Android app: {arg}"
    if cmd_type == "wake_unlock":
        subprocess.run(["input", "keyevent", "KEYCODE_WAKEUP"], check=False)
        return "Sent wakeup keyevent to Android device."
    return f"Android handled {cmd_type}"
