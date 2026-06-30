const targetUrlPrefix = "https://ytimgf.youtube-anime.com/"

function findFirstMatchingImage() {
  const images = document.querySelectorAll("img");

  for (let img of images) {
    if (img.src.startsWith(targetUrlPrefix)) {
      return img.src
    }
  }
  return null;
}

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action === "getImageURL") {
    sendResponse({ imgUrl: findFirstMatchingImage() });
  }
});