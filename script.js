// ---------- contact form ----------
(() => {
  // The one setting to fill in: paste your deployed Apps Script web app URL between the quotes
  // (it ends in /exec; see apps-script/README.md). Until then the form shows the error message.
  const APPS_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbz_AOBa3fVFzcR3tk08tBIGGz4e-R3IPfbRtqzgTI4FJ5MQfaGgOxc0GZ2jLKV5CaY2/exec";
  const EMAIL = "ashganwiki@gmail.com";

  const form = document.getElementById("contact-form");
  const status = document.getElementById("contact-status");
  const button = document.getElementById("contact-send");

  function show(kind, text) {
    status.className = "contact-status " + kind;
    status.textContent = text;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const f = form.elements;
    const data = {
      name: f.name.value.trim(),
      email: f.email.value.trim(),
      organisation: f.organisation.value.trim(),
      message: f.message.value.trim(),
      page: location.origin + location.pathname, // saved in the "Page" column
      website: f.website.value, // honeypot
    };
    if (!data.name || !data.message || !/^\S+@\S+\.\S+$/.test(data.email)) {
      show("err", "Please add your name, a valid email and a message.");
      return;
    }
    // A bot filled the hidden field: pretend it worked, send nothing.
    if (data.website) { form.reset(); show("ok", "Thanks! Your message has been sent."); return; }

    button.disabled = true;
    show("", "Sending…");
    try {
      if (APPS_SCRIPT_URL.startsWith("[")) throw new Error("not configured");
      // text/plain keeps this a "simple" request, so the browser skips the CORS preflight.
      const res = await fetch(APPS_SCRIPT_URL, {
        method: "POST",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(data),
      });
      const out = await res.json();
      if (!res.ok || !out.ok) throw new Error(out.error || "Request failed");
      form.reset();
      show("ok", "Thanks! Your message has been sent. I'll reply by email soon.");
    } catch (err) {
      show("err", "Sorry, that didn't go through. Please try again, or email " + EMAIL + " directly.");
    }
    button.disabled = false;
  });
})();
