async function update() {
    const res = await fetch("/api/status");
    const data = await res.json();
    document.getElementById("status").innerText =
        "Threat Probability: " + (data.probability * 100).toFixed(2) + "%";
}
setInterval(update, 5000);
update();
