async function signup() {
    let name=document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    if(!name && !email && !password){
    document.getElementById("result").innerText = "Please Fill All Fields";
    return
    }
    let response = await fetch("http://127.0.0.1:8000/signup", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name:name,
            email: email,
            password: password
        })
    });

    let data = await response.json();

    document.getElementById("result").innerText = data.status;
}
