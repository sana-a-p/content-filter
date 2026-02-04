const button = document.getElementById("check");
const result = document.getElementById("result");

button.addEventListener("click", () => {
  result.innerText = "Analyzing...";

  chrome.runtime.sendMessage("ANALYZE", (response) => {

    // Safety check
    if (chrome.runtime.lastError) {
      result.innerText = "Error: Cannot reach background service";
      return;
    }

    if (!response) {
      result.innerText = "No response received";
      return;
    }

    // 🔹 THIS IS WHERE YOUR CODE GOES
    if (response.status === "OK") {
      if (response.label === "SAFE") {
        result.innerText = "✅ Content is SAFE";
      } else {
        result.innerText =
          "⚠ Unsafe Content Detected (" + response.label + ")\n\n" +
          "Masked Caption Preview:\n" +
          response.masked_preview;
      }
    } else if (response.status === "NO_CAPTIONS") {
      result.innerText = "No captions available for this video";
    } else if (response.error) {
      result.innerText = "Error: " + response.error;
    }
  });
});
