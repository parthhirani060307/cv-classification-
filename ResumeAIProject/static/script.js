
const form = document.getElementById("resumeForm");
const fileInput = document.getElementById("resume");
const dropArea = document.getElementById("dropArea");
const fileInfo = document.getElementById("fileInfo");
const statusBox = document.getElementById("status");
const analyzeButton = document.getElementById("analyzeButton");
const results = document.getElementById("results");

const MAX_SIZE = 5 * 1024 * 1024;

fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];

    results.classList.add("hidden");
    statusBox.className = "status hidden";
    fileInfo.classList.add("hidden");

    if (!file) return;

    const extension = file.name.split(".").pop().toLowerCase();

    if (!["pdf", "docx"].includes(extension)) {
        fileInput.value = "";
        showStatus("Please select a PDF or DOCX file.", true);
        return;
    }

    if (file.size > MAX_SIZE) {
        fileInput.value = "";
        showStatus("The file must be smaller than 5 MB.", true);
        return;
    }

    fileInfo.textContent =
        "Selected file: " + file.name +
        " (" + (file.size / (1024 * 1024)).toFixed(2) + " MB)";

    fileInfo.classList.remove("hidden");
});

function showStatus(message, isError = false) {
    statusBox.textContent = message;
    statusBox.className = isError
        ? "status error"
        : "status success";
}

function displayResults(data) {
    document.getElementById("wordCount").textContent =
        data.word_count;

    document.getElementById("skillCount").textContent =
        data.skill_count;

    const skillsList = document.getElementById("skillsList");
    const noSkills = document.getElementById("noSkills");

    skillsList.replaceChildren();

    if (data.skills.length > 0) {
        noSkills.classList.add("hidden");

        data.skills.forEach((skill) => {
            const tag = document.createElement("span");
            tag.className = "skill-tag";
            tag.textContent = skill;
            skillsList.appendChild(tag);
        });
    } else {
        noSkills.classList.remove("hidden");
    }

    const aiUnavailable = document.getElementById("aiUnavailable");
    const aiAvailable = document.getElementById("aiAvailable");

    if (data.ai_detection.available) {
        aiUnavailable.classList.add("hidden");
        aiAvailable.classList.remove("hidden");

        const score = data.ai_detection.score;

        document.getElementById("aiScore").textContent =
            score.toFixed(1) + "%";

        document.getElementById("aiProgress").style.width =
            score + "%";
    } else {
        aiAvailable.classList.add("hidden");
        aiUnavailable.classList.remove("hidden");

        aiUnavailable.querySelector(".notice").textContent =
            data.ai_detection.message;
    }

    results.classList.remove("hidden");
    results.scrollIntoView({ behavior: "smooth" });
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const file = fileInput.files[0];

    if (!file) {
        showStatus("Please select a resume first.", true);
        return;
    }

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing Resume...";
    results.classList.add("hidden");
    statusBox.className = "status hidden";

    const formData = new FormData();
    formData.append("resume", file);

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        displayResults(data);
        showStatus("Resume analyzed successfully.");

    } catch (error) {
        showStatus(error.message, true);
    } finally {
        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze Resume →";
    }
});

document.getElementById("resetButton").addEventListener("click", () => {
    form.reset();
    fileInfo.classList.add("hidden");
    results.classList.add("hidden");
    statusBox.className = "status hidden";
    document.getElementById("aiProgress").style.width = "0%";

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
});
