// Landing page hero background: a grid of tiny sage-green dots on a canvas.
// Idle: a slow, gentle wave. Cursor: nearby dots grow and brighten, then ease back.
// Click/tap: a soft ripple spreads out. Plain JS, no library.
(() => {
  const hero = document.querySelector(".hero");
  const canvas = document.getElementById("hero-bg");
  if (!hero || !canvas || !canvas.getContext) return;
  const ctx = canvas.getContext("2d");

  // Layout safety net: the canvas must never take part in page layout, whatever the stylesheet says
  // (an old cached styles.css would otherwise let the canvas grow the hero and resize forever).
  canvas.style.cssText = "position:absolute;left:0;top:0;width:100%;height:100%;z-index:0;pointer-events:none;";
  if (getComputedStyle(hero).position === "static") hero.style.position = "relative";
  const content = hero.querySelector(".wrap");
  if (content) { content.style.position = "relative"; content.style.zIndex = "1"; }

  const reduceQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  const GREEN = "95, 125, 87"; // the safari sage green (#5f7d57)

  // Tunables
  const BASE_R = 1.15;        // resting dot radius (px)
  const GROW_R = 3.4;         // extra radius at full influence
  const BASE_A = 0.2;         // resting opacity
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
  let raf = 0, running = false, inView = true;

  function resize() {
    const rect = hero.getBoundingClientRect();
    w = Math.max(1, Math.round(rect.width));
    h = Math.max(1, Math.round(rect.height));
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    spacing = w < 640 ? 38 : 26; // fewer dots on phones
    cols = Math.ceil(w / spacing) + 1;
    rows = Math.ceil(h / spacing) + 1;
    levels = new Float32Array(cols * rows);
    draw(performance.now(), reduceQuery.matches);
  }

  function toLocal(e) {
    const r = canvas.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  }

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

        const r = BASE_R + wave * 0.35 + lvl * GROW_R;
        const a = Math.min(0.85, BASE_A + wave * WAVE_A + lvl * GLOW_A);

        if (lvl > 0.12) { // a soft halo behind brighter dots
          ctx.fillStyle = `rgba(${GREEN}, ${(lvl * 0.16).toFixed(3)})`;
          ctx.beginPath();
          ctx.arc(x, y, r + 4 + lvl * 4, 0, 6.2832);
          ctx.fill();
        }
        ctx.fillStyle = `rgba(${GREEN}, ${a.toFixed(3)})`;
        ctx.beginPath();
        ctx.arc(x, y, r, 0, 6.2832);
        ctx.fill();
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
    if (reduceQuery.matches || document.hidden || !inView || running) return;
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

  if ("ResizeObserver" in window) new ResizeObserver(resize).observe(hero);
  else window.addEventListener("resize", resize);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver((entries) => {
      inView = entries[0].isIntersecting;
      if (inView) applyMotionPreference(); else stop();
    }).observe(hero);
  }

  resize();
  applyMotionPreference();
})();
