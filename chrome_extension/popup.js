const button = document.getElementById("check");
const result = document.getElementById("result");

button.addEventListener("click", () => {
  result.innerText = "Analyzing...";

  chrome.runtime.sendMessage("ANALYZE", (response) => {
    if (chrome.runtime.lastError) {
      result.innerText = "Error communicating with background";
      console.error(chrome.runtime.lastError);
      return;
    }

    if (!response) {
      result.innerText = "No response received";
      return;
    }

    if (response.error) {
      result.innerText = "Error: " + response.error;
    } else if (response.status === "NO_CAPTIONS") {
      result.innerText = "No captions available for this video";
    } else {
      result.innerText = "Content Category: " + response.label;
    }
  });
});
