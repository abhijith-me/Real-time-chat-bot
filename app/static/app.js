const messagesEl = document.getElementById("messages");
const statusEl = document.getElementById("status");
const form = document.getElementById("composer");
const input = document.getElementById("input");

const protocol = window.location.protocol === "https:" ? "wss" : "ws";
const socket = new WebSocket(`${protocol}://${window.location.host}/ws`);

function addBubble(sender, text) {
  const bubble = document.createElement("div");
  bubble.className = `bubble ${sender}`;
  bubble.textContent = text;
  messagesEl.appendChild(bubble);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

socket.addEventListener("open", () => {
  statusEl.textContent = "Connected — replies are instant.";
});
socket.addEventListener("close", () => {
  statusEl.textContent = "Disconnected. Refresh to reconnect.";
});
socket.addEventListener("message", (event) => {
  const { sender, text } = JSON.parse(event.data);
  addBubble(sender, text);
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text || socket.readyState !== WebSocket.OPEN) return;
  socket.send(text);
  input.value = "";
  input.focus();
});
