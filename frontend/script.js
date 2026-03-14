let chart;

async function ask() {

let question = document.getElementById("question").value;

if(question.trim() === "") return;

let chat = document.getElementById("chatbox");

/* Show user message */
chat.innerHTML += "<p><b>You:</b> " + question + "</p>";

/* AI thinking indicator */
chat.innerHTML += "<p id='loading'><i>QueryMind is analyzing your question...</i></p>";

/* Scroll down */
chat.scrollTop = chat.scrollHeight;

let response = await fetch("http://127.0.0.1:8000/ask?question=" + question, {
method: "POST"
});

let data = await response.json();

/* Remove loading message */
document.getElementById("loading").remove();

/* Show generated SQL */
chat.innerHTML += "<p><b>SQL:</b> " + data.generated_sql + "</p>";

/* Format result nicely */
let resultText = data.result.map(row => Object.values(row).join(", ")).join("<br>");

chat.innerHTML += "<p><b>Result:</b><br>" + resultText + "</p>";

/* Show execution time */
chat.innerHTML += "<p><b>Execution Time:</b> " + data.execution_time + " seconds</p>";

/* Draw chart */
createChart(data.result);

/* Clear input */
document.getElementById("question").value = "";

/* Scroll down */
chat.scrollTop = chat.scrollHeight;
}


/* Chart creation */

function createChart(data){

if(!data || data.length === 0) return;

let labels = data.map(row => Object.values(row)[0]);

let values = data.map((_, i) => i + 1);

let ctx = document.getElementById("chart");

/* Destroy previous chart */
if(chart) chart.destroy();

chart = new Chart(ctx, {
type: "bar",
data: {
labels: labels,
datasets: [{
label: "Query Result",
data: values
}]
}
});

}