# JARVIS Omni Control

Modular personal AI assistant & remote PC/Android control suite.

## Structure
- `web/` — GitHub Pages remote control dashboard & AI chat UI
- `pc-agent/` — Windows PC automation, voice MFCC verification, gameplay runner, media generator, and guarded actions
- `android-agent/` — Direct Android/Termux listener & device action runner
- `supabase/` — Database schema, Realtime publication, and RLS policies

## Quick Setup
1. Run `supabase/schema.sql` in your Supabase SQL Editor.
2. Add your Supabase URL and Anon Key in `web/config.js` and `pc-agent/config.py`.
3. Install Python dependencies: `pip install -r pc-agent/requirements.txt`.
4. Enroll your voiceprint first (`python pc-agent/voice_gate.py enroll`), then start `main_listener.py`.
5. Host `web/` on GitHub Pages to command your devices remotely.
