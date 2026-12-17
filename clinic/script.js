(() => {
  const API = "/api/chat";
  const log = document.getElementById("log");
  const form = document.getElementById("form");
  const input = document.getElementById("input");
  const send = document.getElementById("send");
  const BOT = "clinic"; // which FAQ the shared /api/chat backend answers from
  const STARTERS = ["What are your opening hours?", "How do I book an appointment?", "Which insurance do you accept?", "What do I do in an emergency?"];
  let busy = false;

  const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Turn the FAQ's plain text into paragraphs and lists (escaped first).
  function format(text) {
    const blocks = esc(text).split(/\n{2,}/);
    return blocks.map((block) => {
      const lines = block.split("\n");
      const out = []; let list = null, kind = null;
      for (const line of lines) {
        const ul = line.match(/^- (.*)/), ol = line.match(/^\d+\. (.*)/);
        const k = ul ? "ul" : ol ? "ol" : null;
        if (k) {
          if (kind !== k) { if (list) out.push(`</${kind}>`); out.push(`<${k}>`); kind = k; list = true; }
          out.push(`<li>${(ul || ol)[1]}</li>`);
        } else {
          if (list) { out.push(`</${kind}>`); list = null; kind = null; }
          out.push(`<p>${line}</p>`);
        }
      }
      if (list) out.push(`</${kind}>`);
      return out.join("");
    }).join("");
  }

  function scroll() { log.scrollTop = log.scrollHeight; }

  function addBubble(who, html) {
    const row = document.createElement("div");
    row.className = `row ${who}`;
    const b = document.createElement("div");
    b.className = "bubble";
    b.innerHTML = html;
    row.appendChild(b);
    log.appendChild(row);
    scroll();
    return row;
  }

  function addMeta(text) {
    const m = document.createElement("div");
    m.className = "meta";
    m.innerHTML = text;
    log.appendChild(m);
  }

  function addChips(items, handoff, question) {
    if (!items.length && !handoff) return;
    const wrap = document.createElement("div");
    wrap.className = "chips";
    if (handoff) {
      const wa = document.createElement("button");
      wa.type = "button"; wa.className = "chip wa"; wa.textContent = "💬 Continue on WhatsApp";
      wa.addEventListener("click", () => {
        addBubble("bot", format(
          "In the live version this opens the clinic's WhatsApp with your question already typed" +
          (question ? `: “${question}”` : "") + ".\n\nThis demo clinic is fictional, so nothing is sent."));
        wa.disabled = true;
      });
      wrap.appendChild(wa);
    }
    for (const q of items) {
      const c = document.createElement("button");
      c.type = "button"; c.className = "chip"; c.textContent = q;
      c.addEventListener("click", () => ask(q));
      wrap.appendChild(c);
    }
    log.appendChild(wrap);
    scroll();
  }

  function typing() {
    const row = document.createElement("div");
    row.className = "row bot";
    row.innerHTML = '<div class="bubble typing" aria-label="typing"><span></span><span></span><span></span></div>';
    log.appendChild(row); scroll();
    return row;
  }

  async function ask(text) {
    text = (text || "").trim();
    if (!text || busy) return;
    busy = true; send.disabled = true; input.value = "";
    addBubble("me", esc(text));
    const t = typing();
    const started = Date.now();
    let data;
    try {
      const res = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message: text, bot: BOT }) });
      data = await res.json();
      if (!res.ok) throw new Error(data.error || "Request failed");
    } catch (e) {
      data = { type: "error", answer: "Sorry, I couldn't reach the server just now. Please try again in a moment.", suggestions: [] };
    }
    // A short natural pause so the reply doesn't feel jumpy.
    const wait = Math.max(0, 450 - (Date.now() - started));
    await new Promise((r) => setTimeout(r, wait));
    t.remove();
    addBubble("bot", format(data.answer));
    const fixes = data.corrected ? Object.values(data.corrected) : [];
    if (data.type === "answer") {
      addMeta(`<span class="pill">From the FAQ: ${esc(data.topic)}</span>${fixes.length ? `<span>· read as “${esc(fixes.join(", "))}”</span>` : ""}`);
    }
    addChips(data.suggestions || [], !!data.handoff, text);
    busy = false; send.disabled = false; input.focus({ preventScroll: true });
  }

  form.addEventListener("submit", (e) => { e.preventDefault(); ask(input.value); });
  document.getElementById("try-btn").addEventListener("click", (e) => { e.preventDefault(); input.focus(); });

  addBubble("bot", format("Muraho! 👋 I'm the Amahoro Family Clinic assistant.\n\nAsk me about opening hours, appointments, services, insurance or how to find us. I can't give medical advice."));
  addChips(STARTERS, false);
  // Start at the top so the greeting is the first thing seen.
  log.style.scrollBehavior = "auto"; log.scrollTop = 0; log.style.scrollBehavior = "";
})();
