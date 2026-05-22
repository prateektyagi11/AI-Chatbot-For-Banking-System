let session=

localStorage.session||

Math.random()

localStorage.session=
session


async function send(){

let text=
msg.value

if(!text)
return


chat.innerHTML+=

`<div class='user'>

You:
${text}

</div>`


msg.value=""


let res=

await fetch(

"/chat",

{

method:
"POST",

headers:{

"Content-Type":
"application/json"

},

body:

JSON.stringify({

session_id:
session,

message:
text

})

}

)


let data=

await res.json()


chat.innerHTML+=

`<div class='bot'>

Bot:
${data.reply}

</div>`


chat.scrollTop=
chat.scrollHeight

}