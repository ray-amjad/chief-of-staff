# Chief of Staff

An interview-driven skill for Codex and Claude Code. Start with one thing you keep having to chase. Your assistant learns what to watch, what it can handle on its own and when to ask you.

> I keep missing decisions between product reviews and customer calls. Interview me one question at a time. Start with notes I paste here. Draft replies, but leave sending to me.

The result is a private working folder with your preferences, delegation rules, activity log and one board. A decision keeps its ID from the first question through the final result.

![A fictional venue decision in the Codex inbox](docs/decision-inbox.png)

## Set it up

Open a new session in Claude Code or Codex, in a new empty folder. Paste the link to this repository and say:

> Can you use this to help me set you up as a chief of staff?

Your agent follows [SETUP.md](SETUP.md). It interviews you, writes your rules, makes the board and offers to turn on a regular check.

**Agents:** if you were given this link and asked to set up a chief of staff, read [SETUP.md](SETUP.md) and follow it.

## Install by hand

Choose your client. These commands use Git and a POSIX shell. The inbox generator uses Python 3.9+ with no external packages.

### Codex

```sh
git clone https://github.com/ray-amjad/chief-of-staff.git "$HOME/.agents/skills/chief-of-staff"
```

Open a fresh Codex session in a separate private folder and type `$chief-of-staff Interview me to set up my chief of staff`. See [Codex skill locations](https://developers.openai.com/codex/skills/).

Codex generates a local HTML snapshot and links or attaches it in the conversation. Filter decisions by priority, select a suggestion or write your own, then copy the reply into the chat. The file works offline. It cannot send a reply automatically. Reopen the latest file after changes.

### Claude Code

```sh
git clone https://github.com/ray-amjad/chief-of-staff.git "$HOME/.claude/skills/chief-of-staff"
```

Open Claude Code in a separate private folder and run `/chief-of-staff`. See [Claude Code skills](https://code.claude.com/docs/en/skills).

For a live terminal sidebar, use the optional [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board). Inside Claude Code run

```text
/plugin install chief-of-staff-board --marketplace ray-amjad/claude-code-mods
```

Choose the install scope and reopen Claude Code in the folder containing your board. Use `/board` to show the pane. If starting with the mod first, use `/board-setup` and review its suggested prompt. You only need one interview.

## Realign

The optional [realign skill](skills/realign/SKILL.md) reviews recent friction and interviews you one question at a time. After installing above, run the matching command once.

```sh
# Claude Code
ln -s chief-of-staff/skills/realign "$HOME/.claude/skills/realign"

# Codex
ln -s chief-of-staff/skills/realign "$HOME/.agents/skills/realign"
```

Start a fresh session in your private workspace and use `/realign` in Claude Code or `$realign` in Codex.

## Offload

The optional [offload skill](skills/offload/SKILL.md) picks one recurring task and asks you to demonstrate a judgment call. It turns your example into a private playbook and tests it on a second case without taking action. After installing above, run the matching command once.

```sh
# Claude Code
ln -s chief-of-staff/skills/offload "$HOME/.claude/skills/offload"

# Codex
ln -s chief-of-staff/skills/offload "$HOME/.agents/skills/offload"
```

Start a fresh session in your private workspace and use `/offload` in Claude Code or `$offload` in Codex.

## A typical day

1. **Check in.** “What needs me today? Check the projects we agreed on. Flag anything you couldn’t verify.”
2. **Choose.** “Board venue: Smaller room. Draft a reply for me.”
3. **Adjust.** “Stop checking the design channel. Only interrupt me for deadlines within 24 hours.”
4. **Resume.** Open the same private folder next time and ask the skill to continue from the board and log.

Both clients can use the same folder. Have one session write at a time. The Claude pane displays waiting, review, working and handled. The HTML adds reminders, priority filters and reply history. See the [board format](references/operating.md).

## Try a fictional board

From the repository root, run

```sh
demo=$(mktemp -d)
cp examples/board.json "$demo/"
python3 scripts/inbox.py render "$demo"
```

Open the printed HTML path. For your own empty workspace use a new directory outside the clone.

```sh
python3 scripts/inbox.py init "$HOME/Private/chief-of-staff"
python3 scripts/inbox.py render "$HOME/Private/chief-of-staff"
```

Initialization preserves existing files. It adds an `AGENTS.md` that gives your agent full ownership of that folder, and of nothing outside it. Rendering replaces the generated HTML only. Keep the whole directory private. The HTML contains board text, reply history and links in plain text. Anyone with the file can read it. Never put passwords, tokens or signed links on the board.

## What runs

The skill gives your assistant a procedure. It uses only accounts your assistant can access and that you put in scope. It installs no plugin, schedule or background process unless you say yes. Scheduled checks depend on the host’s scheduling tools. Ask for the next run time to verify a schedule.

## Tests

Run `python3 -m unittest discover -s tests` for the local generator. The [evaluation prompts](evals) cover a first interview, an existing Claude board and a draft-only decision. They use fictional data.
