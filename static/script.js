const form = document.getElementById("email-form");
const generateBtn = document.getElementById("generate-btn");
const regenerateBtn = document.getElementById("regenerate-btn");
const copyBtn = document.getElementById("copy-btn");
const errorMessage = document.getElementById("error-message");
const loadingState = document.getElementById("loading-state");
const resultArea = document.getElementById("result-area");
const emptyState = document.getElementById("empty-state");
const generatedSubject = document.getElementById("generated-subject");
const generatedBody = document.getElementById("generated-body");
const copyFeedback = document.getElementById("copy-feedback");

const requiredFields = ["recipient_name", "sender_name", "purpose", "tone"];

function getFormData() {
    return {
        recipient_name: document.getElementById("recipient_name").value.trim(),
        sender_name: document.getElementById("sender_name").value.trim(),
        purpose: document.getElementById("purpose").value.trim(),
        tone: document.getElementById("tone").value,
        details: document.getElementById("details").value.trim(),
    };
}

function clearFieldErrors() {
    requiredFields.forEach((fieldId) => {
        document.getElementById(fieldId).classList.remove("invalid");
    });
}

function validateForm() {
    clearFieldErrors();
    const data = getFormData();
    let isValid = true;

    requiredFields.forEach((fieldId) => {
        const field = document.getElementById(fieldId);
        if (!data[fieldId]) {
            field.classList.add("invalid");
            isValid = false;
        }
    });

    if (!isValid) {
        showError("Please fill in all required fields.");
    }

    return isValid;
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}

function hideError() {
    errorMessage.textContent = "";
    errorMessage.classList.add("hidden");
}

function setLoading(isLoading) {
    generateBtn.disabled = isLoading;
    regenerateBtn.disabled = isLoading;
    copyBtn.disabled = isLoading;

    if (isLoading) {
        loadingState.classList.remove("hidden");
        resultArea.classList.add("hidden");
        emptyState.classList.add("hidden");
    } else {
        loadingState.classList.add("hidden");
    }
}

function showResult(subject, body) {
    generatedSubject.value = subject;
    generatedBody.value = body;
    resultArea.classList.remove("hidden");
    emptyState.classList.add("hidden");
    regenerateBtn.disabled = false;
    copyBtn.disabled = false;
}

async function generateEmail() {
    if (!validateForm()) {
        return;
    }

    hideError();
    setLoading(true);
    copyFeedback.classList.add("hidden");

    const data = getFormData();

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(data),
        });

        const result = await response.json();

        if (!response.ok) {
            showError(result.error || "Something went wrong. Please try again.");
            emptyState.classList.remove("hidden");
            return;
        }

        showResult(result.subject, result.body);
    } catch (error) {
        showError("Unable to reach the server. Please make sure the Flask app is running.");
        emptyState.classList.remove("hidden");
    } finally {
        setLoading(false);
    }
}

form.addEventListener("submit", (event) => {
    event.preventDefault();
    generateEmail();
});

regenerateBtn.addEventListener("click", () => {
    generateEmail();
});

copyBtn.addEventListener("click", async () => {
    const subject = generatedSubject.value.trim();
    const body = generatedBody.value.trim();

    if (!subject && !body) {
        return;
    }

    const emailText = `Subject: ${subject}\n\nBody:\n${body}`;

    try {
        await navigator.clipboard.writeText(emailText);
        copyFeedback.classList.remove("hidden");
        setTimeout(() => {
            copyFeedback.classList.add("hidden");
        }, 2000);
    } catch (error) {
        showError("Unable to copy to clipboard. Please copy the text manually.");
    }
});
