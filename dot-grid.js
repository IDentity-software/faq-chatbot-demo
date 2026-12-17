// Landing page background: a grid of tiny slate-grey plus signs on a fixed, full-viewport canvas behind the whole page.
// Idle: a slow, gentle wave. Cursor: nearby plus signs grow and brighten, then ease back.
// Click/tap: a soft ripple spreads out. Plain JS, no library.
(() => {
  const canvas = document.getElementById("dot-grid");
  if (!canvas || !canvas.getContext) return;
  const ctx = canvas.getContext("2d");

  // Layout safety net: the canvas is fixed to the viewport and never takes part in page layout, whatever
  // the stylesheet says (an old cached styles.css must not be able to break the page). It sits behind
  // everything, so <body> must not paint its own background over it (<html> paints the page colour).
  canvas.style.position = "fixed"; canvas.style.left = "0"; canvas.style.top = "0";
  canvas.style.zIndex = "-1"; canvas.style.pointerEvents = "none";
  document.body.style.background = "transparent";

  const reduceQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  const DOT = "58, 68, 85"; // the landing page's slate (#3a4455)

  // Tunables
  const BASE_ARM = 2.1;       // resting half-length of a plus arm (px)
  const WAVE_ARM = 0.5;       // extra arm length at a wave crest
  const GROW_ARM = 3.4;       // extra arm length at full influence
  const BASE_W = 1;           // resting line width (px): thin and clean
  const GROW_W = 0.6;         // extra line width at full influence
  const BASE_A = 0.16;        // resting opacity
  const WAVE_A = 0.1;         // extra opacity at a wave crest
  const GLOW_A = 0.5;         // extra opacity at full influence
  const CURSOR_RADIUS = 150;  // how far the cursor's glow reaches
  const EASE = 0.1;           // how quickly dots follow their target (smaller = softer)
  const RIPPLE_LIFE = 1800;   // ms
  const RIPPLE_SPEED = 0.22;  // px per ms
  const RIPPLE_WIDTH = 46;    // thickness of the ring

  let w = 0, h = 0, dpr = 1, spacing = 26;
  let cols = 0, rows = 0, levels = new Float32Array(0);
  const pointer = { x: 0, y: 0, active: false };
  let ripples = [];
  let raf = 0, running = false;

  function resize() {
    w = Math.max(1, document.documentElement.clientWidth || window.innerWidth);
    h = Math.max(1, window.innerHeight);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.style.width = w + "px"; canvas.style.height = h + "px";
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    spacing = w < 640 ? 38 : 26; // fewer dots on phones
    cols = Math.ceil(w / spacing) + 1;
    rows = Math.ceil(h / spacing) + 1;
    levels = new Float32Array(cols * rows);
    draw(performance.now(), reduceQuery.matches);
  }

  // The canvas fills the viewport, so pointer client coordinates are canvas coordinates:
  // glow and ripples stay under the cursor however far the page is scrolled.
  function toLocal(e) { return { x: e.clientX, y: e.clientY }; }

  function onMove(e) {
    const p = toLocal(e);
    pointer.x = p.x; pointer.y = p.y;
    pointer.active = p.x >= -CURSOR_RADIUS && p.x <= w + CURSOR_RADIUS && p.y >= -CURSOR_RADIUS && p.y <= h + CURSOR_RADIUS;
  }
  function onDown(e) {
    const p = toLocal(e);
    if (p.x < 0 || p.x > w || p.y < 0 || p.y > h) return;
    ripples.push({ x: p.x, y: p.y, t0: performance.now() });
    if (ripples.length > 6) ripples.shift();
    start();
  }
  function onLeave() { pointer.active = false; }

  // Draw one frame. `still` = reduced motion: a frozen, flat grid.
  function draw(now, still) {
    ctx.clearRect(0, 0, w, h);
    const t = still ? 0 : now;
    ripples = ripples.filter((r) => now - r.t0 < RIPPLE_LIFE);
    let moving = pointer.active || ripples.length > 0;

    for (let j = 0; j < rows; j++) {
      for (let i = 0; i < cols; i++) {
        const x = i * spacing, y = j * spacing;
        const idx = j * cols + i;

        // idle wave: a slow diagonal swell, 0..1
        const wave = still ? 0 : 0.5 + 0.5 * Math.sin(x * 0.011 + y * 0.007 - t * 0.0007);

        // target influence from the cursor and any ripples, 0..1
        let target = 0;
        if (!still) {
          if (pointer.active) {
            const dx = x - pointer.x, dy = y - pointer.y;
            const d2 = dx * dx + dy * dy;
            if (d2 < CURSOR_RADIUS * CURSOR_RADIUS) {
              const f = 1 - Math.sqrt(d2) / CURSOR_RADIUS;
              target = f * f * (3 - 2 * f); // smoothstep falloff
            }
          }
          for (const r of ripples) {
            const age = now - r.t0;
            const dist = Math.hypot(x - r.x, y - r.y);
            const delta = Math.abs(dist - age * RIPPLE_SPEED);
            if (delta < RIPPLE_WIDTH) {
              const ring = 1 - delta / RIPPLE_WIDTH;
              const fade = 1 - age / RIPPLE_LIFE;
              target = Math.max(target, ring * ring * fade * 0.95);
            }
          }
        }

        // ease toward the target so dots grow quickly but settle back softly
        const prev = levels[idx];
        const lvl = prev + (target - prev) * (target > prev ? 0.22 : EASE);
        levels[idx] = lvl;
        if (lvl > 0.004) moving = true;

        const arm = BASE_ARM + wave * WAVE_ARM + lvl * GROW_ARM;
        const a = Math.min(0.85, BASE_A + wave * WAVE_A + lvl * GLOW_A);

        ctx.strokeStyle = `rgba(${DOT}, ${a.toFixed(3)})`;
        ctx.lineWidth = BASE_W + lvl * GROW_W;
        ctx.beginPath();
        ctx.moveTo(x - arm, y); ctx.lineTo(x + arm, y);
        ctx.moveTo(x, y - arm); ctx.lineTo(x, y + arm);
        ctx.stroke();
      }
    }
    return moving;
  }

  function frame() {
    raf = 0;
    if (!running) return;
    draw(performance.now(), false);
    raf = requestAnimationFrame(frame);
  }
  function start() {
    if (reduceQuery.matches || document.hidden || running) return;
    running = true;
    raf = requestAnimationFrame(frame);
  }
  function stop() {
    running = false;
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
  }

  // Wire everything up, or leave a still grid for reduced motion.
  function applyMotionPreference() {
    stop();
    if (reduceQuery.matches) {
      ripples = []; pointer.active = false; levels.fill(0);
      draw(performance.now(), true);
    } else {
      start();
    }
  }

  window.addEventListener("pointermove", onMove, { passive: true });
  window.addEventListener("pointerdown", onDown, { passive: true });
  document.addEventListener("pointerleave", onLeave);
  window.addEventListener("pointerup", (e) => { if (e.pointerType !== "mouse") onLeave(); }, { passive: true });
  window.addEventListener("pointercancel", onLeave, { passive: true });
  window.addEventListener("blur", onLeave);
  document.addEventListener("visibilitychange", () => (document.hidden ? stop() : applyMotionPreference()));
  if (reduceQuery.addEventListener) reduceQuery.addEventListener("change", applyMotionPreference);

  window.addEventListener("resize", resize);
  resize();
  applyMotionPreference();
})();
