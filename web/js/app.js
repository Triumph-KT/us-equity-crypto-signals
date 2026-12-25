// Find the paragraph with id="status" in the HTML
const statusText = document.getElementById("status");

// Ask the backend for /api/health
fetch("/api/health")
    // When the reply arrives, read it as JSON
    .then((response) => response.json())
    // Then put the value of "status" into the paragraph
    .then((data) => {
        statusText.textContent = "API status: " + data.status;
    })
    // If something goes wrong, say so on the page
    .catch(() => {
        statusText.textContent = "API not reachable";
    });
