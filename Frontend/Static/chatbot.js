async function loadhistory() {

    let response = await fetch("/history");

    let data = await response.json();

    let historyDiv = document.getElementById("history");

    historyDiv.innerHTML = "";

    data.messages.forEach(chat => {

        historyDiv.innerHTML += `

        <div class="user-message">
            <b>You:</b><br><br>
            ${chat.question}
        </div>

        <div class="ai-message">
            <b>AI:</b><br><br>
            ${chat.answer.replace(/\n/g, "<br>")}
        </div>

        `;
    });

    historyDiv.scrollTop = historyDiv.scrollHeight;
}



async function aireply() {

    let questionInput = document.getElementById("question");

    let question = questionInput.value;

    if(question.trim() === ""){
        return;
    }

    let historyDiv = document.getElementById("history");



    historyDiv.innerHTML += `

    <div class="user-message">
        <b>You:</b><br><br>
        ${question}
    </div>

    `;

    historyDiv.scrollTop = historyDiv.scrollHeight;

    questionInput.value = "";



    let response = await fetch("/user",
    {
        method: "POST",

        headers: {
            "content-type": "application/json"
        },

        body: JSON.stringify({
            text: question
        })
    });

    let data = await response.json();



    historyDiv.innerHTML += `

    <div class="ai-message">
        <b>AI:</b><br><br>
        ${data.output.replace(/\n/g, "<br>")}
    </div>

    `;

    historyDiv.scrollTop = historyDiv.scrollHeight;
}



document.getElementById("question").addEventListener("keypress", function(event){

    if(event.key === "Enter"){
        aireply();
    }

});



window.onload = loadhistory;





async function logout() {

    await fetch("/logout",{
        method:"POST"
    });

    window.location.href = "/login";
}