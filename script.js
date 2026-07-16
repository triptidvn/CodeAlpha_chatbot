const chatWindow = document.getElementById("chat-window");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");

function addMessage(text, sender, confidence) {
  const messageEl = document.createElement("div");
  messageEl.className = `message ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  messageEl.appendChild(bubble);

  if (sender === "bot" && typeof confidence === "number") {
    const conf = document.createElement("div");
    conf.className = "confidence";
    conf.textContent = `confidence: ${confidence}`;
    messageEl.appendChild(conf);
  }

  chatWindow.appendChild(messageEl);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = userInput.value.trim();
  if (!text) return;

  addMessage(text, "user");
  userInput.value = "";

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const data = await response.json();
    addMessage(data.reply, "bot", data.confidence);
  } catch (err) {
    addMessage("Sorry, something went wrong. Please try again.", "bot");
  }
});
