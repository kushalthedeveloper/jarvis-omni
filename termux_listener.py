import os
import time
from supabase import create_client
from phone_actions import run_phone_action

SUPABASE_URL = os.getenv("SUPABASE_URL", "https://ygoyovpqbgqlavasftpf.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_ANON_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inlnb3lvdnBxYmdxbGF2YXNmdHBmIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTczNTI1NDcsImV4cCI6MjExMjkyODU0N30.JnFMW3E8vs14szO-hrSbKiJ1vGrPMM9xGK3P_L5nmBY")

sb = create_client(SUPABASE_URL, SUPABASE_KEY)

def loop_phone() -> None:
    print("JARVIS Android/Termux listener active...")
    while True:
        rows = sb.table("device_commands").select("*").eq("target_device", "phone").eq("status", "pending").execute().data or []
        for row in rows:
            cmd_id = row["id"]
            sb.table("device_commands").update({"status": "running"}).eq("id", cmd_id).execute()
            res = run_phone_action(row["command_type"], row.get("payload") or {})
            sb.table("device_commands").update({"status": "done", "result_text": res}).eq("id", cmd_id).execute()
        time.sleep(2)

if __name__ == "__main__":
    loop_phone()
