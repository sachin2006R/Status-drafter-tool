function generateStatus() {
    fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: document.getElementById("name").value,
            status_type: document.getElementById("status_type").value,
            completed: document.getElementById("completed").value,
            in_progress: document.getElementById("in_progress").value,
            blockers: document.getElementById("blockers").value,
            notes: document.getElementById("notes").value
        })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("output").innerText = data.status;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}
