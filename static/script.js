let filter = "";

function setFilter(p) {
    filter = p;
}

async function fetchLogs() {
    let url = "/data";
    if (filter) url += "?protocol=" + filter;

    const res = await fetch(url);
    const data = await res.json();

    const table = document.getElementById("logs");
    table.innerHTML = "";

    data.forEach(p => {
        let alertClass = p.alert.includes("⚠️") ? "alert" : "";

        let row = `
        <tr>
            <td>${p.time}</td>
            <td>${p.src}</td>
            <td>${p.dst}</td>
            <td>${p.protocol}</td>
            <td class="${alertClass}">${p.alert}</td>
        </tr>
        `;
        table.innerHTML += row;
    });

    const container = document.querySelector(".log-container");
    container.scrollTop = container.scrollHeight;
}

setInterval(fetchLogs, 1500);