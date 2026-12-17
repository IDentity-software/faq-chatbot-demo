# Contact form backend (Google Apps Script)

Saves each message from the landing page contact form as a new row in the Google Sheet
**Website contact form messages**. No API keys: the script runs as you, from inside the sheet.

Columns in row 1 (already set up): `Received at | Name | Email | Company | Message | Page`.
The form's "Organisation" field is saved in the **Company** column.

## Setup

1. Open the sheet **Website contact form messages**, then **Extensions > Apps Script**.
2. Delete the sample code and paste in the whole of `Code.gs` from this folder. Save.
3. (Optional check) In the function drop-down choose `testSubmission`, click **Run**, and approve the
   permission prompt. A test row should appear in the sheet. Delete that row afterwards.
4. Click **Deploy > New deployment**, gear icon > **Web app**.
   - **Execute as:** Me
   - **Who has access:** Anyone
5. Click **Deploy**, approve the permissions, and copy the **Web app URL** (it ends in `/exec`).
6. Paste that URL into the `APPS_SCRIPT_URL` constant at the top of the root `script.js`
   (replace `[YOUR APPS SCRIPT URL]`, keep the quotes). Commit and deploy the site as usual.

## Notes

- The script writes to the **first tab**. To use another tab, set `SHEET_NAME` at the top of `Code.gs`.
- If you change `Code.gs` later: **Deploy > Manage deployments > Edit (pencil) > Version: New version >
  Deploy**. The URL stays the same. Plain "Save" does not update the live web app.
- Spam: a hidden `website` field is ignored by people but filled in by bots. Bot submissions are dropped.
  The script also checks the fields again on the server and neutralises values that start with `=`, `+`, `-`
  or `@` so they cannot run as spreadsheet formulas.
- "Who has access: Anyone" means anyone with the URL can post a message, which is what a public form needs.
  They can only add rows. They cannot read or change the sheet.
