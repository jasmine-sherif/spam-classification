const example = document.getElementById("example");
const message = document.getElementById("message");
const result = document.getElementById("result");

example.addEventListener("change", () => {
  message.value = example.value;
  if (example.value) check();
});

document.getElementById("check").addEventListener("click", check);

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

async function check() {
  if (!message.value.trim()) return;
  const response = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: message.value }),
  });
  const data = await response.json();

  document.querySelectorAll(".stamp").forEach((stamp) => {
    const verdict = data.predictions[stamp.dataset.model];
    stamp.textContent = verdict;
    stamp.className = "stamp " + (verdict === "spam" ? "is-spam" : "is-ham");
    void stamp.offsetWidth; // restart the stamp animation on every check
    stamp.classList.add("is-new");
  });

  // Highlight the placeholder words so it's clear what the cleaning changed.
  document.getElementById("cleaned").innerHTML = escapeHtml(data.cleaned).replace(/_[A-Z]+_/g, "<mark>$&</mark>");
  result.hidden = false;
}
