import time
from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY, OWNER_EMAIL, OWNER_PASSWORD
from pc_actions import execute_pc_action
from game_bot import run_gameplay_command
from media_gen import generate_project_asset
from social_guard import handle_social_or_payment

sb = create_client(SUPABASE_URL, SUPABASE_KEY)

def sign_in_if_configured() -> None:
    if OWNER_EMAIL and OWNER_PASSWORD:
        try:
            sb.auth.sign_in_with_password({"email": OWNER_EMAIL, "password": OWNER_PASSWORD})
            print(f"Authenticated PC listener as {OWNER_EMAIL}")
        except Exception as exc:
            print(f"Auth warning (continuing with anon key): {exc}")
    else:
        print("OWNER_PASSWORD not set; listening with configured Supabase key.")

def process_row(row: dict) -> None:
    if row.get("target_device") != "pc" or row.get("status") != "pending":
        return
    cmd_id = row["id"]
    cmd_type = row["command_type"]
    payload = row.get("payload") or {}
    sb.table("device_commands").update({"status": "running"}).eq("id", cmd_id).execute()

    if cmd_type == "play_game":
        result = run_gameplay_command(payload)
    elif cmd_type == "generate_asset":
        result = generate_project_asset(payload)
    elif cmd_type in ("payment_guard", "social_reply"):
        result = handle_social_or_payment(cmd_type, payload)
    else:
        result = execute_pc_action(cmd_type, payload)

    sb.table("device_commands").update({"status": "done", "result_text": result}).eq("id", cmd_id).execute()
    print(f"Completed {cmd_id}: {result}")

def poll_once() -> None:
    rows = sb.table("device_commands").select("*").eq("target_device", "pc").eq("status", "pending").execute().data or []
    for r in rows:
        process_row(r)

if __name__ == "__main__":
    print("JARVIS PC listener started...")
    sign_in_if_configured()
    while True:
        poll_once()
        time.sleep(2)
