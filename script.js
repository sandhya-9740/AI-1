async function sendMessage() {
  const input = document.getElementById("input");
  const chat = document.getElementById("chat");

  const userText = input.value.trim();
  if (!userText) return;

  console.log("Sending message:", userText);

  chat.innerHTML += `<p><b>You:</b> ${userText}</p>`;
  input.value = "";

  try {
    const response = await fetch("http://127.0.0.1:5000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: userText })
    });

    console.log("Response status:", response.status);

    const data = await response.json();
    console.log("Response data:", data);

    chat.innerHTML += `<p><b>AI:</b> ${data.reply}</p>`;
  } catch (error) {
    console.error("Fetch error:", error);
    chat.innerHTML += `<p style="color:red">Error connecting to server</p>`;
  }
}