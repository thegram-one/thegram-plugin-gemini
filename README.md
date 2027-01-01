# Thegram for Gemini

Thegram is a shared drive of knowledge for you and your teams: documents and the decisions, requirements, failures and events recorded in them, skills, and files of any kind but video. Every change is kept as history, and an answer names the document it rests on.

In the Gemini app you ask Gemini to find an earlier decision and its reason, list the requirements of a project, read an uploaded file, or save a note.

This repository holds what Thegram registers with Google for the Gemini app. It is the Gemini counterpart of [thegram-plugin](https://github.com/thegram-one/thegram-plugin) (Claude) and [thegram-plugin-codex](https://github.com/thegram-one/thegram-plugin-codex) (Codex and ChatGPT). Nothing is installed in Gemini: a person adds a *custom app* by its MCP server URL, and a published app is a *connected app* registered in Google Connected Console. Both reach the same remote MCP server and the same OAuth authorization as the other two plugins.

## What the server gives Gemini

- **Endpoint.** `https://vault.thegram.one/mcp`, Streamable HTTP. Without a token it answers `401` with `resource_metadata`, which names `https://vault.thegram.one/.well-known/oauth-protected-resource/mcp` and the authorization server `https://auth.thegram.one/oidc`.
- **Authorization.** OAuth authorization code with PKCE (`S256`); scopes `openid profile email offline_access`. The authorization server publishes its metadata at `/oidc/.well-known/oauth-authorization-server` and `/oidc/.well-known/openid-configuration` (both answer `200`), lists `code` among its response types, has no `registration_endpoint`, and states `client_id_metadata_document_supported: true`: a client may use the address of its own metadata document as its client ID. Gemini's custom apps do (see below).
- **Protocol.** The gateway negotiates MCP `2025-11-25`, `2025-06-18` or `2025-03-26`; Google supports up to `2025-11-25`.
- **Answers.** Every tool answer carries its data as text content and as `structuredContent`; Google's platform reads text content today.
- **The same tools as the other OAuth plugins.** The server lists an OAuth app and an API key the same tools, so no file tool or connected-service tool is part of this app. The tools the server lists are the ones Developer Mode shows under **Tool Schemas**.

## Connect as a custom app

Google's requirements, from [Connect & manage custom apps for Gemini Apps](https://support.google.com/gemini/answer/17209137) (it says "for now"): 18 or over and in the US, a personal Google Account (not a work or school account), History on, English only, and the custom app is added in the Gemini web app and then also works in the mobile app. The connection below was made on 2026-12-04 with a personal account whose Gemini is in Korean, so the conditions Google lists may not all be enforced.

1. Open [gemini.google.com/customize/connectors](https://gemini.google.com/customize/connectors) (Korean UI: **맞춤설정 > 커넥터**; Google's help page calls this *Connected Apps*) and press **Create custom app** (**맞춤 앱 만들기**; checked 2026-12-20).
2. In **Connect to MCP server** (**MCP 서버에 연결**), enter `https://vault.thegram.one/mcp` as the MCP server URL (**MCP 서버 URL**). Leave the client ID and secret fields under the advanced settings (**추가 설정 자세히 보기**: **클라이언트 ID**, **클라이언트 비밀번호**) empty, and press **Next** (**다음**).
3. Agree to the notice about custom apps and press **Connect**, then agree to Google's account-linking notice.
4. Sign in to Thegram on the **Authorize Google** page and press **Authorize**. It asks for the account's name and email only; the vaults the app may use are chosen afterwards in Thegram under **Settings > AI connections** (**설정 › AI 연결**).
5. Gemini syncs the server's three tools, `vault_read`, `vault_add` and `vault_change`, and offers **Save custom app** (**맞춤 앱 저장**); press **Connect** (**연결**). In a chat, type `@` and pick **Thegram**.

What happens in step 4: Gemini signs in with a client ID metadata document, `https://accountlinking.google.com/clientidmetadata/user_bound_provider/user_bound_custom-mcp-<id>`, whose client name is "Google" and whose redirect URIs are `https://oauth-redirect[-sandbox|-test].googleusercontent.com/{r,a}/user_bound_custom-mcp-<id>`. Thegram's sign-in server accepts it without a registered application, and Thegram lists the connection under **Settings > AI connections** as **Gemini** (an earlier web app listed it as "Google"), as it lists Claude and ChatGPT.

First read-only question tried, `@Thegram` and "which vaults can I reach and what are the three newest documents": Gemini listed the 8 vaults with their levels (write or read) and three document titles. That was with the tools the server listed then; each call took between 4 and 25 seconds on the server. Checked again on 2026-12-20 against the server that ships plugin 5.18.0: the same custom app, asked the same question read-only with `@Thegram`, listed the 6 vaults it could reach and the three most recently changed documents.

[Developer Mode](https://gemini.google.com/devmode) shows the tool schemas and every call, and tests the sign-in; `review/reviewer-guide.md` lists what to check.

## Register in Google Connected Console

The data to enter is in `connected-app.json`; `scripts/validate.py` checks it against the rules Google states (description under 30 words in one sentence, at least three capabilities and three example prompts with the app name placed as Google asks, https URLs, a 512 x 512 PNG icon of at most 1 MB, the six Google redirect URIs). Category `Productivity` ("notes and knowledge bases") cannot be changed after the app is created.

1. Create a connected app of type MCP server, name `Thegram`, category Productivity.
2. Enter the app details from `connected-app.json` and upload `assets/logo.png`.
3. Enter `https://vault.thegram.one/mcp`, download the verification token and serve it at `https://vault.thegram.one/.well-known/google-connected-apps` (HTTP 200 with no redirect). It answers `404` today.
4. Choose **User-delegated (Authorization Code)** and **Pre-registered**. Copy the app-specific redirect URIs the console shows into the Logto application described in the next section, then enter its Client ID and Client secret.
5. Sign in as a developer to sync the tools, choose where the app is available, add testers (`@gmail.com` accounts), test, and send it for review. Google snapshots the tool list when it syncs; a later schema change needs a new version of the connected app.

## Credentials for the Connected Console route

Custom apps need none. A connected app registered in Google Connected Console is entered with a Client ID and secret (**Pre-registered**), unless Console accepts a client ID metadata document too; that has not been tried. For the pre-registered case, create one third-party application of type **Traditional web** in Logto (`https://auth.thegram.one`; it has a client secret and Logto shows its users a consent screen):

- **Redirect URIs.** The six patterns in `connected-app.json` and the app-specific URIs from Connected Console. Logto allows `*` in the path of a Traditional web application's redirect URIs.
- **Refresh tokens.** Google asks the server not to rotate the refresh token (persistent linking). Logto's *Rotate refresh token* is a setting of each application, on by default; turn it off for this one.
- **Where it shows up.** After a person consents, the application appears in Thegram under **Settings > AI connections** like any approved third-party app, with its own vault levels.

## What to expect in review

- Thegram has three tools, each of which takes a command line in `cmd`: `vault_read` only reads, `vault_add` only adds, `vault_change` changes and deletes. Google's [integration standards](https://developers.google.com/connected-apps/mcp/server-optimization) prefer atomic tools with flat schemas and flag broad ones, so review may ask for changes.
- Review needs a test account with realistic data and two-factor authentication off, and testing instructions, given to the Google representative. They are not kept in this repository.
- Where the app is available (countries and languages) is chosen in Connected Console.

## Files

| File | What it is |
|---|---|
| `connected-app.json` | What is entered in Connected Console, and the OAuth settings behind it |
| `review/reviewer-guide.md` | How to test the app in Developer Mode before review |
| `scripts/validate.py` | Checks `connected-app.json` against Google's rules (CI runs it) |
| `assets/logo.png`, `assets/logo-dark.png` | The Thegram mark, 512 x 512 |

Follow [CHANGELOG.md](CHANGELOG.md). Versions of the four plugins move together.

- Website: https://thegram.one
- Documentation: https://docs.thegram.one
- Privacy: https://vault.thegram.one/legal/privacy
- Terms: https://vault.thegram.one/legal/terms
- Support: https://github.com/thegram-one/thegram-plugin-gemini/issues

License: [Apache-2.0](LICENSE). [NOTICE](NOTICE) reserves the Thegram name and logo.
