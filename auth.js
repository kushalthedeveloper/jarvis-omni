import { SUPABASE_URL, SUPABASE_ANON_KEY } from "./config.js";

export const sb = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

const statusBadge = document.getElementById("auth-status");
const voiceStatus = document.getElementById("voice-status");

document.getElementById("login-btn").onclick = async () => {
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;
  const { error } = await sb.auth.signInWithPassword({ email, password });
  if (error) {
    voiceStatus.textContent = "Login failed: " + error.message;
    return;
  }
  statusBadge.textContent = "Owner Active";
  statusBadge.style.background = "#005f73";
  voiceStatus.textContent = "Console unlocked. Ready for voice or text commands.";
};

document.getElementById("rec-btn").onclick = async () => {
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const recorder = new MediaRecorder(stream);
    const chunks = [];
    voiceStatus.textContent = "Recording 4s voice sample for frequency check...";
    recorder.ondataavailable = (e) => chunks.push(e.data);
    recorder.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      const blob = new Blob(chunks, { type: "audio/webm" });
      const fileName = `cmd_${Date.now()}.webm`;
      const { error } = await sb.storage.from("voice-commands").upload(fileName, blob);
      voiceStatus.textContent = error
        ? "Upload error: " + error.message
        : "Voice sent to PC/Phone frequency verifier!";
    };
    recorder.start();
    setTimeout(() => recorder.stop(), 4000);
  } catch (err) {
    voiceStatus.textContent = "Mic error: " + err.message;
  }
};
