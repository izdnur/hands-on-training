const UPLOAD_FAILED_MESSAGE =
  "The upload failed. Check that the app is still running, then try again.";
const MISSING_CLAUSE_NOTE = "Not found in the agreement.";
const UNCONFIRMED_QUOTE_NOTE =
  "No exact quote could be confirmed. Check this clause in the contract.";
const RATING_LABELS = { green: "Green", amber: "Amber", red: "Red" };

const uploadButtons = document.querySelectorAll("button[data-input]");
const statusMessage = document.querySelector("#status");
const resultsSection = document.querySelector("#results");
const headline = document.querySelector("#headline");
const summary = document.querySelector("#summary");
const cardList = document.querySelector("#cards");
const cardTemplate = document.querySelector("#card-template");

function showStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("error", isError);
}

function createCard(clause) {
  const card = cardTemplate.content.cloneNode(true);
  card.querySelector(".card-name").textContent = clause.name;
  const rating = card.querySelector(".rating");
  rating.textContent = RATING_LABELS[clause.rating];
  rating.classList.add(`rating-${clause.rating}`);

  const quote = card.querySelector(".quote");
  const quoteNote = card.querySelector(".quote-note");
  if (clause.quote) {
    quote.textContent = clause.quote;
    quoteNote.remove();
  } else {
    quote.remove();
    quoteNote.textContent = clause.found ? UNCONFIRMED_QUOTE_NOTE : MISSING_CLAUSE_NOTE;
  }

  card.querySelector(".reason").textContent = clause.reason;

  const suggestion = card.querySelector(".suggestion");
  if (clause.suggestion) {
    suggestion.querySelector(".suggestion-text").textContent = clause.suggestion;
  } else {
    suggestion.remove();
  }

  return card;
}

function showCards(clauses = []) {
  cardList.replaceChildren(...clauses.map(createCard));
}

// Calling this without a review hides the section and removes the cards.
function showResults(review) {
  resultsSection.hidden = !review;
  headline.textContent = review?.headline ?? "";
  summary.textContent = review?.summary ?? "";
  showCards(review?.clauses);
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
