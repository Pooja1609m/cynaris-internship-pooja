
const API_URL = "http://127.0.0.1:8000";

let datasetId = null;
let salesChart = null;

// Upload CSV file
async function uploadCSV() {
    const fileInput = document.getElementById("csvFile");
    const status = document.getElementById("uploadStatus");
    const info = document.getElementById("datasetInfo");

    if (!fileInput.files.length) {
        status.textContent = "Please select a CSV file first.";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    status.textContent = "Uploading CSV...";

    try {
        const response = await fetch(`${API_URL}/cia/upload`, {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Upload failed");
        }

        datasetId = result.dataset_id;

        status.textContent = result.message;
        info.innerHTML = `
            <p><strong>File:</strong> ${escapeHTML(result.filename)}</p>
            <p><strong>Rows:</strong> ${result.rows}</p>
            <p><strong>Columns:</strong> ${result.columns.join(", ")}</p>
        `;

    } catch (error) {
        status.textContent = "Upload error: " + error.message;
    }
}

// Analyze dataset using PandasAI
async function analyzeData() {
    const question = document.getElementById("question").value.trim();
    const status = document.getElementById("analysisStatus");
    const answer = document.getElementById("answer");

    if (!datasetId) {
        status.textContent = "Please upload a CSV dataset first.";
        return;
    }

    if (!question) {
        status.textContent = "Please enter a question.";
        return;
    }

    status.textContent = "Analyzing data with AI...";
    answer.textContent = "";

    try {
        const response = await fetch(`${API_URL}/cia/analyze`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                dataset_id: datasetId,
                question: question
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Analysis failed");
        }

        status.textContent = "Analysis completed successfully.";

        answer.textContent = result.answer || "No answer returned.";

        if (result.chart) {
            renderChart(result.chart);
        } else {
            status.textContent += " No chart was generated for this question.";
        }

    } catch (error) {
        status.textContent = "Analysis error: " + error.message;
    }
}

// Render chart using Chart.js
function renderChart(chartData) {
    const ctx = document.getElementById("salesChart").getContext("2d");

    if (salesChart) {
        salesChart.destroy();
    }

    salesChart = new Chart(ctx, {
        type: chartData.type,
        data: {
            labels: chartData.labels,
            datasets: chartData.datasets.map(dataset => ({
                label: dataset.label,
                data: dataset.data,
                backgroundColor: [
                    "#2563eb",
                    "#0d9488",
                    "#f59e0b",
                    "#8b5cf6",
                    "#ec4899"
                ],
                borderWidth: 1
            }))
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                title: {
                    display: true,
                    text: chartData.title
                },
                legend: {
                    display: true
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

// Safely display text received from API
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}
// ==========================================
// W8D1 - EXECUTIVE SUMMARY GENERATION
// ==========================================

async function generateExecutiveReport() {
    if (!datasetId) {
        alert("Please upload a CSV file first.");
        return;
    }

    const status = document.getElementById("reportStatus");
    const summaryBox = document.getElementById("executiveSummary");
    const insightBox = document.getElementById("insightList");
    const downloadBox = document.getElementById("pptDownload");

    status.textContent = "Generating executive summary and PowerPoint...";
    summaryBox.textContent = "";
    insightBox.innerHTML = "";
    downloadBox.innerHTML = "";

    try {
        const response = await fetch(`${API_URL}/cia/executive-summary`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                dataset_id: datasetId,
                question: "Generate executive summary"
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Report generation failed.");
        }

        status.textContent = "Executive report generated successfully!";

        summaryBox.textContent = result.summary;

        insightBox.innerHTML = `
            <h3>Five Data Insights</h3>
            <ol>
                ${result.insights.map(item => `<li>${escapeHTML(item)}</li>`).join("")}
            </ol>
        `;

        downloadBox.innerHTML = `
            <a href="${API_URL}${result.ppt_download_url}" download>
                Download Executive PowerPoint
            </a>
        `;

    } catch (error) {
        status.textContent = "Error: " + error.message;
    }
}