function analyze() {
    let data = {
        people: document.getElementById("people").value,
        temp: document.getElementById("temp").value,
        ventilation: document.getElementById("ventilation").value,
        air: document.getElementById("air").value
    };

    fetch('/analyze', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerHTML = `
            Oxygen: ${data.oxygen}<br>
            Productivity: ${data.productivity}<br>
            Risk: ${data.risk}
        `;

        let list = document.getElementById("suggestions");
        list.innerHTML = "";
        data.suggestions.forEach(s => {
            let li = document.createElement("li");
            li.innerText = s;
            list.appendChild(li);
        });
drawChart(data);
    });
}

function drawChart(data) {
    new Chart(document.getElementById("chart"), {
        type: 'bar',
        data: {
            labels: ['Oxygen', 'Productivity'],
            datasets: [{ data: [data.oxygen, data.productivity] }]
        }
    });
}