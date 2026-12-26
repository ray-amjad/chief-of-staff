# Chief of Staff

A chief of staff is a normal agent session with five things added. It looks after your other agents and brings you only the decisions that need you.

![The Claude desktop app with five numbers on it: the sessions, the regular check, Slack and email, the rules and the board](docs/five-parts.png)

[1. Other sessions](#1-other-sessions) · [2. Heartbeat](#2-a-heartbeat) · [3. Places it checks](#3-places-it-checks) · [4. Rules](#4-rules) · [5. Board](#5-a-board)

*The pictures are mock-ups with example data.*

## Set it up

One setup works in all three: Claude Code in a terminal, the Claude desktop app and Codex. Your agent asks which one you use and sets up the board for it.

Open a new session in Claude Code or Codex, in a new empty folder. Paste the link to this repository and say:

> Can you use this to help me set you up as a chief of staff?

Your agent follows [SETUP.md](SETUP.md). It asks you one question at a time, writes your rules, makes your board and offers to turn on a regular check.

**Agents:** if you were given this link and asked to set up a chief of staff, clone this repository into a temporary folder, not into the person's new folder. Then read [SETUP.md](SETUP.md) and follow it from step 1.

## The five parts

### 1. Other sessions

It starts the work in other sessions and checks on them, through Slack or a terminal workspace such as Herdr or Rex. It does not do the work itself.

![Codex. You ask for three things, and the chief of staff starts three sessions](docs/sessions-codex.png)

### 2. A heartbeat

It wakes itself up, and you choose how often. On each check it looks at every open item and pushes whatever is stuck.

**In Codex**

![A regular check in Codex. The report is finished, the login fix was stuck and is moving again, and the sales page needs a headline](docs/check-codex.png)

**In Claude**

![The same check in the Claude desktop app](docs/check-claude.png)

### 3. Places it checks

Slack, email, Discord, meetings that just ended, or only what you paste in. You choose.

### 4. Rules

`delegation.md` says what it may do alone and what needs your yes.

![The chief of staff folder in an editor, with delegation.md open](docs/rules.png)

### 5. A board

Everything it cannot decide waits here, beside your chat. Pick an answer, press Enter, and it goes back to the chat.

Your decisions are listed on the left, and the open one is on the right. `1` to `3` pick an answer, `4` writes your own, `N` goes to the next decision, and `?` shows every key.

**In Codex**

![The board beside a Codex chat. A headline is picked, sent with Enter, and arrives in the chat](docs/board-codex.gif)

**In Claude**

![The board beside a chat in the Claude desktop app, after the answer has arrived](docs/board-claude.png)

Claude needs [board-inbox](mods/board-inbox/README.md) for this, a small Claude Code mod in this repository. Your agent installs it with you during setup.

In a terminal, the [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board) mod shows the board beside the chat.

## Where it all lives

One private folder on your computer.

| File | What it holds |
|---|---|
| `AGENTS.md` | What this folder is for. `CLAUDE.md` points to it |
| `profile.md` | Your goals, agents, places to check and hours |
| `delegation.md` | What it does alone and what waits for you |
| `board.json` | Every decision and task |
| `log.md` | What happened at each check |
| `tools` | The guide it follows and the board page, copied from here |

## Get better at it together

Two optional skills. Run them in the chief of staff session.

- [**realign**](skills/realign/SKILL.md) interviews you about whatever is causing friction and updates your rules. Use it every few days at first.
- [**offload**](skills/offload/SKILL.md) finds one recurring task it could take over if you showed it once.

Your agent offers to install them during setup. To do it yourself in Claude Code:

```sh
git clone https://github.com/ray-amjad/chief-of-staff.git
mkdir -p ~/.claude/skills
cp -R chief-of-staff/skills/* ~/.claude/skills/
```

For Codex, use `~/.agents/skills` instead of `~/.claude/skills`. Then open a new session and type `/realign` or `/offload` in Claude Code, or `$realign` or `$offload` in Codex.

## What runs, and what stays private

It uses only the accounts your assistant can reach and that you put in scope. It installs no plugin, schedule or background process unless you say yes.

Your chief of staff owns its own folder and nothing outside it. Keep that folder private and away from any copy of this repository. The board holds your notes in plain text, so never put passwords or tokens on it. The board page is served to your own computer only, at a private link. It needs Python 3.9 or newer and no other packages.
