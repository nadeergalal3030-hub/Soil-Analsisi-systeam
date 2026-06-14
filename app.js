// ================= FIREBASE =================
const firebaseConfig = {
    databaseURL: "https://agriculture-project-50082-default-rtdb.firebaseio.com/"
};

firebase.initializeApp(firebaseConfig);

const db = firebase.database();


// ================= CHART =================
let labels = [];
let soilData = [];
let chart;


// ================= WINDOW LOAD =================
window.onload = function () {

    const ctx = document.getElementById("soilChart").getContext("2d");

    chart = new Chart(ctx, {
        type: "line",

        data: {
            labels: labels,

            datasets: [{
                label: "Soil Moisture",
                data: soilData,
                borderWidth: 2,
                fill: false
            }]
        }
    });

};


// ================= FIREBASE LIVE DATA =================
db.ref("SoilAnalysis").on("value", (snap) => {

    const d = snap.val();

    if (!d) return;

    // ================= UPDATE UI =================
    document.getElementById("ph").innerText =
        d.ph ?? "--";

    document.getElementById("soil").innerText =
        d.soil ?? "--";

    document.getElementById("tds").innerText =
        d.tds ?? "--";

    document.getElementById("temp").innerText =
        d.temperature ?? "--";


    // ================= AI REQUEST =================
    fetch("http://127.0.0.1:5000/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            ph: Number(d.ph || 0),

            tds: Number(d.tds || 0),

            soil: Number(d.soil || 0),

            temperature: Number(d.temperature || 0)

        })

    })

        .then((response) => response.json())

        .then((data) => {

            console.log("AI RESPONSE:", data);

            if (data.error) {

                document.getElementById("aiText").innerText =
                    "❌ " + data.error;

                return;
            }

            document.getElementById("aiText").innerText =
                "🌱 Recommended Crop: " + data.crop;

        })

        .catch((error) => {

            console.log("FETCH ERROR:", error);

            document.getElementById("aiText").innerText =
                "❌ AI Server not responding";
        });


    // ================= CHART UPDATE =================
    const time = new Date().toLocaleTimeString();

    labels.push(time);

    soilData.push(d.soil || 0);

    if (labels.length > 20) {

        labels.shift();
        soilData.shift();
    }

    if (chart) {

        chart.update();
    }

});


// ================= CHATBOT =================
function send() {

    const input = document.getElementById("msg");

    const msg = input.value.trim();

    if (!msg) return;

    const box = document.getElementById("chatBox");

    box.innerHTML += `
        <p>
            <b>👨‍🌾 You:</b> ${msg}
        </p>
    `;

    box.scrollTop = box.scrollHeight;


    fetch("http://127.0.0.1:5000/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: msg
        })

    })

        .then((response) => response.json())

        .then((data) => {

            box.innerHTML += `
            <p>
                <b>🤖 Bot:</b> ${data.reply}
            </p>
        `;

            box.scrollTop = box.scrollHeight;

        })

        .catch((error) => {

            console.log(error);

            box.innerHTML += `
            <p style="color:red">
                ❌ Server not responding
            </p>
        `;
        });

    input.value = "";
}