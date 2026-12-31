
async function loadDashboard() {
    try {
        const response = await fetch("/api/dashboard");

        if (!response.ok) {
            throw new Error("Dashboard API failed");
        }

        const data = await response.json();
        const sales = data.sales;

        document.getElementById("orders").textContent =
            sales.sales_summary.total_orders.toLocaleString();

        document.getElementById("completed").textContent =
            sales.sales_summary.completed_orders.toLocaleString();

        document.getElementById("revenue").textContent =
            "PKR " + Number(
                sales.sales_summary.total_revenue
            ).toLocaleString();

        document.getElementById("units").textContent =
            sales.sales_summary.total_units.toLocaleString();

        document.getElementById("products").innerHTML =
            createTable(
                ["Product", "Units Sold", "Revenue"],
                sales.top_products.map(item => [
                    item.product_name,
                    item.units_sold,
                    "PKR " + Number(item.revenue).toLocaleString()
                ])
            );

        document.getElementById("monthly").innerHTML =
            createTable(
                ["Month", "Revenue"],
                sales.monthly_sales.map(item => [
                    item.month,
                    "PKR " + Number(item.net_revenue).toLocaleString()
                ])
            );

        document.getElementById("reviews-data").innerHTML =
            createTable(
                ["Category", "Total Reviews"],
                data.classification.summary.map(item => [
                    item.category,
                    item.total_reviews
                ])
            );

        document.getElementById("recommendations").innerHTML =
            data.recommendations.recommendations
                .map(item => `<p>• ${escapeHTML(item)}</p>`)
                .join("");

    } catch (error) {
        document.getElementById("orders").textContent = "Error";
        console.error(error);
    }
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}

function createTable(headers, rows) {
    return `
        <table>
            <thead>
                <tr>${headers.map(h => `<th>${escapeHTML(h)}</th>`).join("")}</tr>
            </thead>
            <tbody>
                ${rows.map(row => `
                    <tr>
                        ${row.map(cell => `<td>${escapeHTML(cell)}</td>`).join("")}
                    </tr>
                `).join("")}
            </tbody>
        </table>
    `;
}

async function askQuestion() {
    const input = document.getElementById("question");
    const answer = document.getElementById("answer");
    const question = input.value.trim();

    if (!question) {
        answer.textContent = "Please enter a question.";
        return;
    }

    answer.textContent = "AI is searching policy documents...";

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

        answer.innerHTML = `
            <p>${escapeHTML(data.answer).replace(/\n/g, "<br>")}</p>
            <p><strong>Sources:</strong>
            ${escapeHTML((data.sources || []).join(", "))}</p>
        `;

    } catch (error) {
        answer.textContent = "Error: " + error.message;
    }
}

loadDashboard();
