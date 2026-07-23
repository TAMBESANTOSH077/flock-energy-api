async function checkHealth() {

    const response = await fetch("http://127.0.0.1:8000/health");

    const data = await response.json();

    document.getElementById("result").textContent =
        JSON.stringify(data, null, 4);

}