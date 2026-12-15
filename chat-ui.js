import { dispatchCommand } from "./remote-ui.js";

const input = document.getElementById("prompt-input");

function routePrompt(text) {
  const target = document.getElementById("target-device").value;
  const lower = text.toLowerCase();

  if (lower.startsWith("build ") || lower.startsWith("generate ")) {
    return dispatchCommand("pc", "generate_asset", { prompt: text });
  }
  if (lower.includes("play ") || lower.includes("game")) {
    return dispatchCommand(target, "play_game", { prompt: text });
  }
  if (lower.includes("pay ") || lower.includes("send money") || lower.includes("transfer")) {
    return dispatchCommand(target, "payment_guard", { prompt: text, requires_pin: true });
  }
  return dispatchCommand(target, "ai_chat", { prompt: text });
}

document.getElementById("send-btn").onclick = () => {
  const text = input.value.trim();
  if (!text) return;
  routePrompt(text);
  input.value = "";
};

input.addEventListener("keydown", (e) => {
  if (e.key === "Enter") document.getElementById("send-btn").click();
});
