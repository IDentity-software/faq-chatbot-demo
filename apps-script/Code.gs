/**
 * Receives contact-form submissions from the landing page (script.js at the project root) and appends them
 * to the Google Sheet this script is attached to.
 *
 * Columns: Timestamp | Name | Email | Organisation | Message
 */
function doPost(e) {
  try {
    var data = JSON.parse((e && e.postData && e.postData.contents) || "{}");

    // Honeypot: real visitors never see this field, bots fill it in.
    if (data.website) {
      return reply_({ ok: true });
    }

    var name = clean_(data.name, 120);
    var email = clean_(data.email, 160);
    var organisation = clean_(data.organisation, 160);
    var message = clean_(data.message, 2000);

    if (!name || !email || !message) {
      return reply_({ ok: false, error: "Missing fields" });
    }

    var lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      SpreadsheetApp.getActiveSpreadsheet()
        .getActiveSheet()
        .appendRow([new Date(), name, email, organisation, message]);
    } finally {
      lock.releaseLock();
    }
    return reply_({ ok: true });
  } catch (err) {
    return reply_({ ok: false, error: "Server error" });
  }
}

// Trim, cap the length, and stop values starting with = + - @ from running as formulas.
function clean_(value, max) {
  var s = String(value == null ? "" : value).trim().slice(0, max);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function reply_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
