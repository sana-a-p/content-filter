async function getVideoId() {
  const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
  const tab = tabs[0];

  console.log("Active tab:", tab);

  if (!tab || !tab.url || !tab.url.includes("youtube.com/watch")) {
    throw new Error("Not a YouTube video page");
  }

  const url = new URL(tab.url);
  return url.searchParams.get("v");
}

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  console.log("Background received:", msg);

  if (msg !== "ANALYZE") return;

  (async () => {
    try {
      const videoId = await getVideoId();
      console.log("Video ID:", videoId);

      const response = await fetch(
        `http://127.0.0.1:8000/analyze/${videoId}`
      );

      const data = await response.json();
      console.log("Backend response:", data);

      sendResponse(data);
    } catch (err) {
      console.error("Background error:", err);
      sendResponse({ error: err.message });
    }
  })();

  return true;
});
