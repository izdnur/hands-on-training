const UPLOAD_FAILED_MESSAGE =
  "The upload failed. Check that the app is still running, then try again.";

const uploadButtons = document.querySelectorAll("button[data-input]");
const statusMessage = document.querySelector("#status");
const resultsSection = document.querySelector("#results");
const headline = document.querySelector("#headline");
const summary = document.querySelector("#summary");

function showStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("error", isError);
}

// Calling this without a review hides the section.
function showResults(review) {
  resultsSection.hidden = !review;
  headline.textContent = review?.headline ?? "";
  summary.textContent = review?.summary ?? "";
}

function setButtonsDisabled(isDisabled) {
  for (const button of uploadButtons) {
    button.disabled = isDisabled;
  }
}

async function uploadAgreement(fileInput) {
  const [file] = fileInput.files;
  if (!file) return;

  showResults();
  showStatus(`Reading ${file.name}. Please wait...`);
  setButtonsDisabled(true);
  try {
    const formData = new FormData();
    formData.append("file", file);
    const response = await fetch("/api/agreements", { method: "POST", body: formData });
    const result = await response.json();

    if (response.ok) {
      showStatus(`Review of ${result.filename} is complete.`);
      showResults(result);
    } else if (typeof result.detail === "string") {
      showStatus(result.detail, true);
    } else {
      throw new Error(`Unexpected response with status ${response.status}`);
    }
  } catch (error) {
    console.error(error);
    showStatus(UPLOAD_FAILED_MESSAGE, true);
  } finally {
    setButtonsDisabled(false);
    // Clearing the value lets the same file be chosen again.
    fileInput.value = "";
  }
}

for (const button of uploadButtons) {
  const fileInput = document.getElementById(button.dataset.input);
  button.addEventListener("click", () => fileInput.click());
  fileInput.addEventListener("change", () => uploadAgreement(fileInput));
}
