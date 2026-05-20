async function uploadpdf(){

    let file =
    document.getElementById("file").files[0];


    let formData = new FormData();

    formData.append("file", file);


    let response = await fetch(
        "/admin",
        {
            method:"POST",
            body:formData
        }
    );


    let data = await response.json();


    document.getElementById("output").innerText =
    data.status;
}




async function logout() {

    await fetch("/logout",{
        method:"POST"
    });

    window.location.href = "/login";
}