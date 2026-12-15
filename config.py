import os

SUPABASE_URL = os.getenv("SUPABASE_URL", "https://ygoyovpqbgqlavasftpf.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inlnb3lvdnBxYmdxbGF2YXNmdHBmIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTczNTI1NDcsImV4cCI6MjExMjkyODU0N30.JnFMW3E8vs14szO-hrSbKiJ1vGrPMM9xGK3P_L5nmBY")
VOICE_PROFILE_PATH = os.getenv("VOICE_PROFILE_PATH", "owner_voiceprint.json")
VOICE_THRESHOLD = float(os.getenv("VOICE_THRESHOLD", "0.92"))
SAMPLE_RATE = 16000
RECORD_SECONDS = 4
