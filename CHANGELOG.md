# Changelog

## 5.24.3 — 2027-01-02

- No change of its own; it keeps the one version it shares with the CLI and the other plugins.

## 5.24.0 — 2027-01-01

- The drive is three tools now: `vault_read` looks and changes nothing (`ls`, `cat`, `search`, `records` and more), `vault_add` adds and never writes over what is there (`cat > file`, `note`, `comment`, `upload`), and `vault_change` changes or removes what is there (`sed -i`, `patch`, `set`, `mv`, `rm`, `undo`, `edit`). Each command is of one tool, and a call holds commands of one tool. `drive_read` and `drive_write` are gone: a conversation that was open before the change starts anew, or connects again.
- `cat >` makes new files, sections and records alone. `patch` without blocks puts a whole new text in place of a section or record you read, `edit --replace` puts another file in place of one, and `set <file>#ct_… status=resolved` closes a thread of comments.
- No changes to the endpoint, permissions or sign-in.

## 5.23.0 — 2027-01-01

- The registration data and the README describe Thegram as what it is, a shared drive of knowledge for you and your teams: documents and the decisions, requirements, failures and events recorded in them, skills, and files of any kind but video. The description, the capabilities and two example prompts are new.
- Gemini has the skills its person chose to have: their own, and a shared one they added on the web.
- What the server tells Gemini at the start is shorter, and its built-in skill is one file.
- No changes to the endpoint, permissions or sign-in.

## 5.22.0 — 2027-01-01

- The drive is two tools now: `drive_read` takes the commands that look (`ls`, `cat`, `search`, `records` and more), changes nothing and is marked read-only, and `drive_write` takes those that change (`cat > file`, `sed -i`, `set`, `note`, `rm` and more). The commands and the paths are the same. A call holds commands of one tool. `vault_drive` is in no list any more; the server still answers an app that knows it. The README says so. An app that was synced before keeps working; sync it again to get the two tools. No changes to the endpoint, permissions or sign-in.

## 5.21.1 — 2026-12-31

- GramHub is gone: the registration data no longer names it. No changes to the endpoint, permissions or sign-in.

## 5.21.0 — 2026-12-31

- Thegram has one tool now, `vault_drive`: the vaults as a drive, used with commands such as `ls`, `cat`, `search` and `cat > file`. The README names it instead of the old tools. The old tools are in no list any more; the server still answers an app that was synced with them.
- The Thegram CLI and the plugins for Claude, ChatGPT and Gemini have one version from here on. No changes to the endpoint, permissions or sign-in.
- README: the custom-app steps use the current Gemini labels (**Create custom app** / **맞춤 앱 만들기**, **Connect to MCP server** / **MCP 서버에 연결**), and record the 2026-12-20 check in which the existing custom app answered an `@Thegram` read-only question. No registration data changes.

## 5.18.0 — 2026-12-20

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; Gemini reads the server's instructions, which now send an agent to one short guide, `@guide/write`, read with the document before its first write, and take a write's receipt as what was stored.
- README no longer names Thegram AI as a reader of the records. No tool or permission changes.

## 5.17.0 — 2026-12-16

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; Gemini reads the server's instructions and tool list, which now include a sixth tool, `vault_curate` settles what a write may have made doubtful; in a vault where curation is off it answers `done` with reason `off` and changes nothing.

## 5.16.0 — 2026-12-10

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; Gemini reads the server's instructions, which now tell an agent to file a person's own to-do or appointment with one `vault_add` note call (`type` task or event), shown in their Thegram home and schedule (thegram-vault PRs 822, 823, 824).

## 5.15.0 — 2026-12-07

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; the server lists an API key the same tools as an OAuth app, and Gemini reads the server's instructions, which now tell an agent to answer a question about an uploaded file from its content, by the file's name (thegram-vault PR 804).

## 5.14.2 — 2026-12-07

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; Gemini reads the server's instructions, which now tell an agent to read `@guide/types` and `@guide/body` before the first write and to write only what is true now.

## 5.14.1 — 2026-12-06

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; Gemini reads the server's instructions, which now tell an agent to read `WORK.md` before task work.

## 5.14.0 — 2026-12-06

- Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. Only the registration data's `version` moves; Gemini reads the server's instructions, which no longer list statuses for decisions, risks and requirements and say only a task needs a criterion once thegram-vault PR 784 is deployed.

## 5.12.0 — 2026-12-04

- First version. The registration data for the Gemini app (`connected-app.json`), the review guide and the check that the data satisfies the rules Google states (`scripts/validate.py`). Gemini connects to the same remote MCP server and the same OAuth authorization as the Claude and Codex/ChatGPT plugins; nothing is installed. Released at the same version as the Claude, Codex/ChatGPT and API-key plugins. The app is not registered with Google yet.
- Connected the Gemini app to `https://vault.thegram.one/mcp` as a custom app on 2026-12-04 and wrote down what happens: no client ID or secret is entered, because Gemini signs in with a client ID metadata document that Thegram's sign-in server accepts. Corrected the README and the review guide, which said a registered Logto application was needed for that route.
