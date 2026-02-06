function addRoommate() {
    const div = document.createElement("div");
    div.className = "row";
    div.innerHTML = `
        <input type="text" placeholder="Name">
        <input type="number" placeholder="Amount Paid">
    `;
    document.getElementById("roommates").appendChild(div);
}

function addExpense() {
    const div = document.createElement("div");
    div.className = "row";
    div.innerHTML = `
        <input type="text" placeholder="Expense Name">
        <input type="number" placeholder="Amount">
    `;
    document.getElementById("expenses").appendChild(div);
}

function calculateRent() {
    const roommates = [];
    document.querySelectorAll("#roommates .row").forEach(row => {
        const inputs = row.querySelectorAll("input");
        roommates.push({
            name: inputs[0].value,
            paid: inputs[1].value
        });
    });

    const expenses = [];
    document.querySelectorAll("#expenses .row").forEach(row => {
        const inputs = row.querySelectorAll("input");
        expenses.push({
            name: inputs[0].value,
            amount: inputs[1].value
        });
    });

    fetch("/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ roommates, expenses })
    })
    .then(res => res.json())
    .then(data => {
        let html = `<h3>Total Expense: ₹${data.total_expense}</h3>`;
        html += `<ul>`;
        data.result.forEach(r => {
            html += `<li>
                ${r.name} → Paid ₹${r.paid}, Share ₹${r.share},
                <strong>${r.balance >= 0 ? "Gets ₹" + r.balance : "Owes ₹" + Math.abs(r.balance)}</strong>
            </li>`;
        });
        html += `</ul>`;
        document.getElementById("result").innerHTML = html;
    });
}
