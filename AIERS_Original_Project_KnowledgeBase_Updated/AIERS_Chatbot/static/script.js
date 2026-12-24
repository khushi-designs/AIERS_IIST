const messages = document.getElementById("messages");
const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const clearButton = document.getElementById("clearChat");

function addMessage(role, text) {
  const row = document.createElement("div");
  row.className = `message ${role === "user" ? "user-message" : "bot-message"}`;

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = role === "user" ? "Y" : "A";

  const wrap = document.createElement("div");
  wrap.className = "bubble-wrap";

  const sender = document.createElement("span");
  sender.className = "sender";
  sender.textContent = role === "user" ? "YOU" : "AIERS ASSISTANT";

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;

  const time = document.createElement("time");
  time.textContent = "Just now";

  wrap.append(sender, bubble, time);
  row.append(avatar, wrap);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(message) {
  const text = message.trim();
  if (!text) return;
  addMessage("user", text);
  input.value = "";
  input.disabled = true;

  const waiting = document.createElement("div");
  waiting.className = "message bot-message";
  waiting.id = "typing";
  waiting.innerHTML = '<div class="message-avatar">A</div><div class="bubble-wrap"><span class="sender">AIERS ASSISTANT</span><div class="bubble">Thinking...</div></div>';
  messages.appendChild(waiting);
  messages.scrollTop = messages.scrollHeight;

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: text})
    });
    const data = await response.json();
    document.getElementById("typing")?.remove();
    if (!response.ok) throw new Error(data.reply || "Something went wrong.");
    addMessage("bot", data.reply);
  } catch (error) {
    document.getElementById("typing")?.remove();
    addMessage("bot", "Sorry, I couldn't connect to the server. Please check that the AIERS website is running and try again.");
  } finally {
    input.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});

document.querySelectorAll("[data-question]").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.dataset.question));
});

clearButton.addEventListener("click", () => {
  messages.innerHTML = "";
  addMessage("bot", "New conversation started! 👋 How can I help you today?");
});

document.getElementById("menuToggle").addEventListener("click", () => {
  document.getElementById("sidebar").classList.toggle("open");
});

document.querySelectorAll(".nav-link").forEach(link => {
  link.addEventListener("click", () => {
    document.getElementById("sidebar").classList.remove("open");
  });
});
