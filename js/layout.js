/* Shared E-Vikas Portal header and footer loader.
   Used by page-template.html for new pages. */
(function () {
  "use strict";

  function loadPart(targetId, filePath) {
    var target = document.getElementById(targetId);
    if (!target) return Promise.resolve();

    return fetch(filePath)
      .then(function (response) {
        if (!response.ok) throw new Error("Could not load " + filePath);
        return response.text();
      })
      .then(function (markup) {
        target.innerHTML = markup;
      })
      .catch(function (error) {
        console.error("E-Vikas layout:", error);
      });
  }

  Promise.all([
    loadPart("site-header", "/components/header.html"),
    loadPart("site-footer", "/components/footer.html")
  ]).then(function () {
    var nav = document.getElementById("nav");
    var button = document.getElementById("menu");

    if (nav && button) {
      button.addEventListener("click", function () {
        var isOpen = nav.classList.toggle("open");
        button.setAttribute("aria-expanded", String(isOpen));
      });

      nav.addEventListener("click", function (event) {
        if (event.target.closest("a")) {
          nav.classList.remove("open");
          button.setAttribute("aria-expanded", "false");
        }
      });
    }

    var year = document.getElementById("yr");
    if (year) year.textContent = new Date().getFullYear();
  });
})();
