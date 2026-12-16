// Restart animated GIFs whenever their slide is shown.
// Browsers start every GIF when the page loads; without this, an animation
// may already be halfway through (or showing its last frame) when the
// presenter reaches its slide.
(function () {
  "use strict";
  function restartGifs(slide) {
    if (!slide) return;
    slide.querySelectorAll('img[src$=".gif"]').forEach((img) => {
      const src = img.getAttribute("src");
      img.setAttribute("src", "");
      img.setAttribute("src", src);
    });
  }
  if (window.Reveal) {
    window.Reveal.on("ready", (event) => restartGifs(event.currentSlide));
    window.Reveal.on("slidechanged", (event) => restartGifs(event.currentSlide));
  }
})();
