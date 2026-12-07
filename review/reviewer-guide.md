# Testing Thegram in Gemini Apps Developer Mode

Run this before sending the connected app for review, and again after any change to the MCP server's tools or instructions. Google snapshots the tool list when it syncs, so a changed schema needs a new version of the connected app.

Use a Google Account that meets Google's conditions for custom apps (18 or over, in the US, personal account, History on, English) and a Thegram account with realistic data and two-factor authentication off. Keep the account and its credentials out of this repository.

## Open the app

1. Go to [gemini.google.com/devmode](https://gemini.google.com/devmode).
2. In **Choose an app**, pick `Thegram` if it is registered in Connected Console, or click **+ Create new** and enter `https://vault.thegram.one/mcp` as a custom app.
3. Open the **Authentication** tab. A custom app in the Gemini app signed in with no client ID or secret (tried 2026-12-04: Gemini uses its own client ID metadata document, which Thegram's sign-in server accepts); whether Developer Mode does the same has not been tried. For the registered connected app use the credentials entered in Connected Console. Sign in to Thegram and consent.

## Check

| Where | What to confirm |
|---|---|
| **Authentication** | The sign-in opens, the consent screen names the app, and the app returns to Gemini signed in. Disconnect and connect again; the app signs in again without an error. Leave it connected past an access token's life and confirm a call still works (the refresh token is not lost). |
| **Tool Schemas** | **Sync schema** lists the tools the server lists to an OAuth app (the same as to an API key, with no file tools). Every tool that changes documents shows **Destructive** or is not **Read-only**, and a tool that only reads shows **Read-only**. Read each description as Google's [standards](https://developers.google.com/connected-apps/mcp/server-optimization) ask: what it is for, where its arguments come from, formats. Note any tool Gemini parses differently from the server's schema. |
| **Event Log** | Each tool call returns `200`; read the request and the response, and confirm the answer text is readable without `structuredContent`. Note latency and payload size of the largest answer. |
| **Environment** | Set another language and another date; the answers still make sense. |
| **Chat preview** | Run each example prompt in `connected-app.json`: the two that start with `@Thegram` and the one that names Thegram in a sentence. Then ask a question that does not name Thegram and see whether Gemini picks the app by itself. |

## Writing

Ask Gemini to save a note. Confirm that Gemini asks you to confirm before a tool that changes documents runs, that nothing is saved before you agree, and that the note shows up in the Thegram vault afterwards. Ask it to change or delete a document and confirm the same.

## Record

For each check write what you saw: the date, the Gemini account type, the Thegram account, the tool list, and the call that failed if one did. A check you did not run is recorded as not run.
