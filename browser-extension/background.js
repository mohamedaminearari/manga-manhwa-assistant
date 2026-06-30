chrome.action.onClicked.addListener((tab) => {
  chrome.tabs.sendMessage(tab.id, { action: "getImageURL" }, async (response) => {
    if (!response || !response.imgUrl) {
      console.log("No Matching images Found.");
      return;
    }

    const imgUrl = response.imgUrl;
    console.log("Found Image:", imgUrl);

    try {
      await navigator.clipboard.writeText(imgUrl);
      console.log("Copied link to clipboard.");
    } catch (err) {
      console.log("Clipboard error:", err);
    }
  });
});