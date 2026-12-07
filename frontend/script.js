async function uploadReport() {
    const fileInput = document.getElementById("reportFile");
    const status = document.getElementById("status");
    const result = document.getElementById("result");
    const summary = document.getElementById("summary");

    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a report.");
        return;
    }

    status.style.color = "#333";
    status.innerText = "Uploading and analyzing report...";
    result.style.display = "none";
    summary.innerText = "";

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch("http://127.0.0.1:8000/analyze-report", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            status.style.color = "#c62828";
            status.innerText = data.message || data.detail || "Error processing report.";
            return;
        }

        status.style.color = "#2e7d32";
        status.innerText = "Report analyzed successfully.";
        result.style.display = "block";
        summary.innerText = data.ai_summary;

        console.log("Extracted Text:", data.extracted_text);
    } catch (error) {
        console.error(error);
        status.style.color = "#c62828";
        status.innerText = "Could not connect to the backend server. Make sure the FastAPI backend is running on http://127.0.0.1:8000.";
    }
}
