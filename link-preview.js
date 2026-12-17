// Link preview for the name in the landing page headline (the link to ashgan.tech).
// On hover or keyboard focus a small card fades in with a live, scaled-down view of the site, its title and
// its URL. Skipped on touch/phone screens, where the plain link is enough. Plain JS, no library.
(() => {
  const link = document.querySelector(".name-link");
  if (!link) return;

  // Only for a real mouse/trackpad on a reasonably wide screen.
  const wideMouse = window.matchMedia("(hover: hover) and (pointer: fine) and (min-width: 760px)");
  if (!wideMouse.matches) return;

  const SITE = "https://www.ashgan.tech/";             // framed address (ashgan.tech redirects here)
  const TITLE = "Ashgan Mustafa — Senior Full-Stack Engineer";
  const SHOW_DELAY = 140, HIDE_DELAY = 90, GAP = 14, MARGIN = 12;

  // Build the card once. The screenshot shows instantly; the live frame is added on first use.
  const card = document.createElement("div");
  card.className = "link-preview";
  card.setAttribute("role", "tooltip");
  card.setAttribute("aria-hidden", "true");
  card.innerHTML =
    '<div class="lp-frame"><img src="/assets/ashgan-tech-preview.png" alt="" width="340" height="212"></div>' +
    '<p class="lp-title"></p><p class="lp-url">ashgan.tech</p>';
  card.querySelector(".lp-title").textContent = TITLE;
  document.body.appendChild(card);
  const frameBox = card.querySelector(".lp-frame");
  let iframe = null;

  function loadFrame() {
    if (iframe) return;
    iframe = document.createElement("iframe");
    iframe.src = SITE;
    iframe.title = "Live preview of ashgan.tech";
    iframe.tabIndex = -1;
    iframe.setAttribute("aria-hidden", "true");
    iframe.setAttribute("sandbox", "allow-scripts allow-same-origin"); // no navigation, popups or forms
    iframe.setAttribute("referrerpolicy", "no-referrer");
    iframe.addEventListener("load", () => iframe.classList.add("ready")); // fade over the screenshot
    frameBox.appendChild(iframe);
  }

  // Put the card below the name, or above it if there is no room, and keep it on screen horizontally.
  function place() {
    const r = link.getBoundingClientRect();
    const w = card.offsetWidth, h = card.offsetHeight;
    const roomBelow = window.innerHeight - r.bottom - GAP - MARGIN;
    const above = roomBelow < h && r.top - GAP - MARGIN >= h;
    let top = above ? r.top - GAP - h : r.bottom + GAP;
    top = Math.max(MARGIN, Math.min(top, window.innerHeight - h - MARGIN));
    const left = Math.max(MARGIN, Math.min(r.left, window.innerWidth - w - MARGIN));
    card.style.left = Math.round(left) + "px";
    card.style.top = Math.round(top) + "px";
    card.classList.toggle("above", above);
  }

  let showTimer = 0, hideTimer = 0, visible = false;
  function show() {
    clearTimeout(hideTimer);
    if (visible) return;
    clearTimeout(showTimer);
    showTimer = setTimeout(() => {
      loadFrame();
      place();
      card.classList.add("show");
      visible = true;
    }, SHOW_DELAY);
  }
  function hide() {
    clearTimeout(showTimer);
    clearTimeout(hideTimer);
    hideTimer = setTimeout(() => {
      card.classList.remove("show");
      visible = false;
    }, HIDE_DELAY);
  }

  link.addEventListener("mouseenter", show);
  link.addEventListener("mouseleave", hide);
  link.addEventListener("focus", show);
  link.addEventListener("blur", hide);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") hide(); });
  window.addEventListener("scroll", () => { if (visible) place(); }, { passive: true });
  window.addEventListener("resize", () => { if (visible) place(); });
  // If the window becomes narrow or a touch device takes over, just hide it.
  if (wideMouse.addEventListener) wideMouse.addEventListener("change", () => { if (!wideMouse.matches) hide(); });
})();
