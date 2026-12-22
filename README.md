# Chief of Staff

One agent that looks after your other agents. You tell it what you want done. It starts the work in other sessions, checks on them, gets stuck ones moving again, and brings you only the decisions that need you. It works in Claude Code and Codex.

![The decision inbox with one question about a sales page headline, three suggested answers and a Send button](docs/decision-inbox.png)

## Set it up

Open a new session in Claude Code or Codex, in a new empty folder. Paste the link to this repository and say:

> Can you use this to help me set you up as a chief of staff?

Your agent follows [SETUP.md](SETUP.md). It interviews you one question at a time, writes your rules, makes your board and offers to turn on a regular check.

**Agents:** if you were given this link and asked to set up a chief of staff, clone this repository into a temporary folder, not into the person's new folder. Then read [SETUP.md](SETUP.md) and follow it.

## What it is made of

It is a normal agent session with five things added.

| Part | What it does | Where it lives |
|---|---|---|
| Reach | Talks to your other agents, for example through Slack, Herdr or Rex | `profile.md` |
| Heartbeat | Wakes itself up to check, less often overnight | Your client's scheduler |
| Places to check | Slack, email, meetings that just ended, or what you paste in | `profile.md` |
| Rules | What it may do alone and what needs your yes | `delegation.md` |
| Board | Every decision waiting for you, also called the decision inbox | `board.json` |

Run only one at a time. Two would message the same agents.

## The board in Claude Code

The [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board) mod shows the board beside your chat. It comes from my [Claude Code mods](https://github.com/ray-amjad/claude-code-mods).

![The board beside a Claude Code chat, with items waiting for an answer](https://raw.githubusercontent.com/ray-amjad/claude-code-mods/main/plugins/chief-of-staff-board/screenshot.png)

Type this inside Claude Code:

```text
/plugin install chief-of-staff-board --marketplace ray-amjad/claude-code-mods
```

Then reopen Claude Code in your chief of staff folder. The board opens by itself, and `/board` brings it back. **Open** goes to the link on an item. **Answer** starts your reply in the prompt box. If you used the setup above, you can skip the mod's own `/board-setup`.

## The board in Codex

Your agent runs one command and gives you a link to open in a browser window beside the chat.

```sh
python3 "$HOME/.agents/skills/chief-of-staff/scripts/inbox.py" serve "$HOME/chief-of-staff"
```

Pick an answer, press Enter, and it arrives in your Codex chat. If that chat is closed, the answer waits until you open it again. The page updates by itself. You can use it without a mouse: arrow keys to move, 1 to 9 to pick an answer, R to write one and O to open the link.

The page is served to your own computer only, at a private link. It needs a Codex version that has `codex queue`. When it cannot reach a Codex chat, the buttons copy your answer so you can paste it. Run the command again from a new chat to send answers there, and use `stop` in place of `serve` to end it.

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

Open a new session in a separate private folder. In Claude Code use `/chief-of-staff`, `/realign` and `/offload`. In Codex use `$chief-of-staff`, `$realign` and `$offload`. See [Claude Code skills](https://code.claude.com/docs/en/skills) and [Codex skills](https://developers.openai.com/codex/skills/).

## Try a fictional board

From a copy of this repository:

```sh
demo=$(mktemp -d)
cp examples/board.json "$demo/"
python3 scripts/inbox.py serve "$demo"
```

Open the link it prints. Run `python3 scripts/inbox.py stop "$demo"` when you are done.

## What runs, and what stays private

The skill gives your assistant a procedure. It uses only the accounts your assistant can reach and that you put in scope. It installs no plugin, schedule or background process unless you say yes.

Your chief of staff has full ownership of its own folder and of nothing outside it. Keep that folder private and away from any copy of this repository. The board holds your notes, replies and links in plain text, so never put passwords, tokens or signed links on it.

## Tests

Run `python3 -m unittest discover -s tests`. The [evaluation prompts](evals) cover a first interview, an existing Claude board and a draft-only decision, with fictional data.
