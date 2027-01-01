
const userText = document.getElementById("userText");
const count = document.getElementById("count");

const analyzeBtn = document.getElementById("analyzeBtn");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const mood = document.getElementById("mood");
const description = document.getElementById("description");
const error = document.getElementById("error");

// Character counter
userText.addEventListener("input", function () {
    count.textContent = userText.value.length;
});

// Analyze sentence
async function analyzeText() {

    const text = userText.value.trim();

    result.classList.add("hidden");
    error.classList.add("hidden");

    if (text === "") {
        error.textContent = "Please enter a sentence first!";
        error.classList.remove("hidden");
        return;
    }

    analyzeBtn.disabled = true;
    loading.classList.remove("hidden");

    try {

        const response = await fetch("/analyze", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: text
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        mood.textContent = data.mood;

        const descriptions = {
            Positive: "Your sentence expresses a positive feeling! 😊",
            Negative: "Your sentence expresses a negative feeling. 😟",
            Neutral: "Your sentence sounds neutral. 😐"
        };

        description.textContent = descriptions[data.mood] ||
            "Sentiment analysis completed.";

        mood.className = data.mood.toLowerCase();

        result.classList.remove("hidden");

    } catch (err) {

        error.textContent = err.message ||
            "Unable to connect to the server.";

        error.classList.remove("hidden");

    } finally {

        loading.classList.add("hidden");
        analyzeBtn.disabled = false;

    }
}
