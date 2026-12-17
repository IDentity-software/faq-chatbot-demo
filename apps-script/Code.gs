/**
 * Contact-form backend for the landing page. Paste this into the Apps Script editor of the Google Sheet
 * "Website contact form messages" (Extensions > Apps Script). It appends one row per submission.
 *
 * Columns (row 1): Received at | Name | Email | Company | Message | Page
 *
 * The page's form (script.js at the project root) sends JSON as text/plain, so the browser makes a
 * simple cross-site request with no preflight. No API keys: the script runs as you and only appends rows.
 */

// Leave empty to write to the first tab. Set to a tab name (for example "Sheet1") to pick one.
var SHEET_NAME = "";

var HEADERS = ["Received at", "Name", "Email", "Company", "Message", "Page"];

function doPost(e) {
  try {
    var data = JSON.parse((e && e.postData && e.postData.contents) || "{}");

    // Honeypot: real visitors never see this field, bots fill it in. Pretend it worked, save nothing.
    if (data.website) {
      return reply_({ ok: true });
    }

    var name = clean_(data.name, 120);
    var email = clean_(data.email, 160);
    var company = clean_(data.organisation, 160);
    var message = clean_(data.message, 2000);
    var page = clean_(data.page, 300);

    if (!name || !message || !/^\S+@\S+\.\S+$/.test(email)) {
      return reply_({ ok: false, error: "Missing or invalid fields" });
    }

    var lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      var sheet = getSheet_();
      // If the sheet is brand new and empty, add the header row first.
      if (sheet.getLastRow() === 0) {
        sheet.appendRow(HEADERS);
      }
      sheet.appendRow([new Date(), name, email, company, message, page]);
    } finally {
      lock.releaseLock();
    }
    return reply_({ ok: true });
  } catch (err) {
    return reply_({ ok: false, error: "Server error" });
  }
}

// Run this once from the editor (select "testSubmission", click Run) to approve permissions and
// check that a row lands in the sheet. It appends one clearly labelled test row; delete it afterwards.
function testSubmission() {
  var out = doPost({
    postData: {
      contents: JSON.stringify({
        name: "Test Person",
        email: "test@example.com",
        organisation: "Test Co",
        message: "Test message from the Apps Script editor. You can delete this row.",
        page: "apps-script test",
        website: ""
      })
    }
  });
  Logger.log(out.getContent());
}

function getSheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = SHEET_NAME ? ss.getSheetByName(SHEET_NAME) : ss.getSheets()[0];
  if (!sheet) {
    throw new Error("Sheet tab not found: " + SHEET_NAME);
  }
  return sheet;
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
