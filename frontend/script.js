async function sendMessage(){

let input=document.getElementById("userInput")

let message=input.value

if(message==="") return

let chatbox=document.getElementById("chatbox")

chatbox.innerHTML+=`

<div class="message user">

<div class="bubble">${message}</div>

</div>

`

input.value=""

chatbox.innerHTML+=`

<div class="message bot" id="typing">

<div class="avatar">🤖</div>

<div class="bubble typing">typing...</div>

</div>

`

chatbox.scrollTop=chatbox.scrollHeight

let response = await fetch("https://quote-recommendation-chatbot-por0.onrender.com/webhooks/rest/webhook",{
method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify({

sender:"user",

message:message

})

})

let data=await response.json()

document.getElementById("typing").remove()

data.forEach(msg=>{

chatbox.innerHTML+=`

<div class="message bot">

<div class="avatar">🤖</div>

<div class="bubble">${msg.text}</div>

</div>

`

})

chatbox.scrollTop=chatbox.scrollHeight


}
