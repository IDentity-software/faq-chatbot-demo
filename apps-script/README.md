# Contact form backend (Google Apps Script)

Saves the contact form on the landing page (`index.html` at the project root) into a Google Sheet.

1. Create a new Google Sheet. Optionally add a header row: `Timestamp, Name, Email, Organisation, Message`.
2. In the Sheet, open **Extensions > Apps Script**.
3. Delete the sample code and paste in the contents of `Code.gs`. Save.
4. Click **Deploy > New deployment**, choose the type **Web app**.
5. Set **Execute as: Me** and **Who has access: Anyone**, then **Deploy** and approve the permissions.
6. Copy the **Web app URL** and paste it into the `APPS_SCRIPT_URL` constant at the top of the contact-form block in the root `script.js` (replacing `[YOUR APPS SCRIPT URL]`).

If you change `Code.gs` later, use **Deploy > Manage deployments > Edit > New version** so the same URL keeps working.
