import { sb } from "./auth.js";

const chatLog = document.getElementById("chat-log");

export function appendLog(sender, text) {
  const line = document.createElement("div");
  line.innerHTML = `<strong>${sender}:</strong> ${text}`;
  chatLog.appendChild(line);
  chatLog.scrollTop = chatLog.scrollHeight;
}

export async function dispatchCommand(target, commandType, payload = {}) {
  const { error } = await sb.from("device_commands").insert({
    target_device: target,
    command_type: commandType,
    payload
  });
  if (error) appendLog("System", "Error: " + error.message);
  else appendLog("You -> " + target.toUpperCase(), `${commandType} ${JSON.stringify(payload)}`);
}

document.querySelectorAll(".btn-grid button").forEach((btn) => {
  btn.onclick = () => {
    const target = document.getElementById("target-device").value;
    const cmd = btn.dataset.cmd;
    const arg = btn.dataset.arg || "";
    dispatchCommand(target, cmd, { arg });
  };
});

sb.channel("cmd-updates")
  .on("postgres_changes", { event: "UPDATE", schema: "public", table: "device_commands" }, (p) => {
    if (p.new.result_text) appendLog("JARVIS", p.new.result_text);
  })
  .subscribe();
