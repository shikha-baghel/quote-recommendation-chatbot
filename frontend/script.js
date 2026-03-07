const chatbox = document.getElementById("chatbox");
const input = document.getElementById("input");

async function sendMessage(text) {

  // User message show
  chatbox.innerHTML += `
  <div class="message user">
    <div class="bubble">${text}</div>
  </div>
  `;

  chatbox.scrollTop = chatbox.scrollHeight;

  // typing animation
  chatbox.innerHTML += `
  <div class="message bot" id="typing">
    <div class="avatar">🤖</div>
    <div class="bubble typing">typing...</div>
  </div>
  `;

  chatbox.scrollTop = chatbox.scrollHeight;

  try {

    let response = await fetch("https://quote-recommendation-chatbot-por0.onrender.com/webhooks/rest/webhook",{
      method:"POST",
      headers:{
        "Content-Type":"application/json"
      },
      body:JSON.stringify({
        sender:"user",
        message:text
      })
    });

    let data = await response.json();

    document.getElementById("typing").remove();

    let botReply = "Sorry, I didn't understand.";

    if(data.length > 0){
      botReply = data[0].text;
    }

    chatbox.innerHTML += `
    <div class="message bot">
      <div class="avatar">🤖</div>
      <div class="bubble">${botReply}</div>
    </div>
    `;

    chatbox.scrollTop = chatbox.scrollHeight;

  } catch(error){

    document.getElementById("typing").remove();

    chatbox.innerHTML += `
    <div class="message bot">
      <div class="avatar">⚠</div>
      <div class="bubble">Server error. Please try again.</div>
    </div>
    `;
  }
}

function send(){

  let text = input.value.trim();

  if(text === "") return;

  sendMessage(text);

  input.value = "";
}
