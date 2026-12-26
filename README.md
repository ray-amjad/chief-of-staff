# Chief of Staff

One agent that looks after your other agents. You tell it what you want done. It starts the work in other sessions, checks on them, gets stuck ones moving again, and brings you only the decisions that need you. It works in Claude Code and Codex.

![A chief of staff above seven agent sessions. It hands out work, drives a stuck session along and brings you in when it needs you](docs/what-it-is.png)

## Set it up

Open a new session in Claude Code or Codex, in a new empty folder. Paste the link to this repository and say:

> Can you use this to help me set you up as a chief of staff?

Your agent follows [SKILL.md](SKILL.md). It interviews you one question at a time, writes your rules, makes your board and offers to turn on a regular check.

**Agents:** if you were given this link and asked to set up a chief of staff, clone this repository into a temporary folder, not into the person's new folder. Then read [SKILL.md](SKILL.md) and follow it from step 1.

## What it is made of

It is a normal agent session with five things added.

| Part | What it does | Where it lives |
|---|---|---|
| Reach | Talks to your other agents, for example through Slack, Herdr or Rex | `profile.md` |
| Heartbeat | Wakes itself up to check, less often overnight | Your client's scheduler |
| Places to check | Slack, email, meetings that just ended, or what you paste in | `profile.md` |
| Rules | What it may do alone and what needs your yes | `delegation.md` |
| Board | Every decision waiting for you, also called the decision inbox | `board.json` |

All of it sits in one private folder on your computer:

![The chief of staff folder with AGENTS.md, profile.md, delegation.md, board.json and log.md](docs/folder.png)

Run only one at a time. Two would message the same agents.

### The heartbeat

![A heartbeat every 30 minutes. Each check looks for new asks, checks each item, pushes stuck work and updates the board](docs/one-check.png)

### The rules

![The file delegation.md splits what the chief of staff does alone from what waits for you on the board](docs/boundary.png)

## The board

The board sits beside your chat. You pick an answer, press Enter, and it goes back to the conversation.

![Two ways to see the board. In a terminal it is a mod beside the chat. In the Codex or Claude desktop app it is a page in the built-in browser](docs/two-boards.png)

**In the Codex and Claude desktop apps** it is a page in the built-in browser. Your agent starts it and gives you the link.

<img src="docs/decision-inbox.png" width="480" alt="The board page with one question about a sales page headline, a recommendation, three answers and a Send button">

Your answer shows up in the chat as your own message. Codex can do this by itself. Claude needs [board-inbox](mods/board-inbox/README.md), a small Claude Code mod in this repository, and your agent installs it with you during setup.

The page updates by itself. You can use it without a mouse: arrow keys to move, 1 to 9 to pick an answer, R to write one and O to open the link. If your chat is busy or closed, the answer waits for it.

**In Claude Code in a terminal** it is the [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board) mod, from my [Claude Code mods](https://github.com/ray-amjad/claude-code-mods).

![The board beside a Claude Code chat, with items waiting for an answer](https://raw.githubusercontent.com/ray-amjad/claude-code-mods/main/plugins/chief-of-staff-board/screenshot.png)

[Step 5 of the setup](SKILL.md#5-set-up-the-board) has the commands for each app.

## A typical day

1. **Morning.** “Good morning.” Then say everything on your mind. It starts a session for each task and tells you what happened overnight.
2. **During the day.** Answer what appears on the board.
3. **Before a break.** “I’m going to lunch. Is there anything urgent that needs me?”
4. **Evening.** “I’m logging off.” It keeps going within your rules and has the next decisions ready in the morning.

## Get better at it together

Two optional skills. Run them in the chief of staff session.

- [**realign**](skills/realign/SKILL.md) interviews you about whatever is causing friction and updates your rules. Use it every few days at first.
- [**offload**](skills/offload/SKILL.md) finds one recurring task it could take over if you showed it once.

## Install by hand

These commands use Git and a POSIX shell. The board needs Python 3.9 or newer and no other packages.

For Claude Code, start with:

```sh
skills="$HOME/.claude/skills"
```

For Codex, start with this instead:

```sh
skills="$HOME/.agents/skills"
```

Then, in the same terminal:

```sh
git clone https://github.com/ray-amjad/chief-of-staff.git "$skills/chief-of-staff"

# Optional
ln -s chief-of-staff/skills/realign "$skills/realign"
ln -s chief-of-staff/skills/offload "$skills/offload"
```

For the board page in Claude, also add the [board-inbox](mods/board-inbox/README.md) mod.

Open a new session in a separate private folder. In Claude Code use `/chief-of-staff`, `/realign` and `/offload`. In Codex use `$chief-of-staff`, `$realign` and `$offload`. See [Claude Code skills](https://code.claude.com/docs/en/skills) and [Codex skills](https://developers.openai.com/codex/skills/).

## What runs, and what stays private

The skill gives your assistant a procedure. It uses only the accounts your assistant can reach and that you put in scope. It installs no plugin, schedule or background process unless you say yes.

Your chief of staff has full ownership of its own folder and of nothing outside it. Keep that folder private and away from any copy of this repository. The board holds your notes, replies and links in plain text, so never put passwords, tokens or signed links on it. The board page is served to your own computer only, at a private link.
