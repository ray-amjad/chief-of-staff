# Set me up as your chief of staff

This guide is for the agent. If someone pasted a link to this repository and asked for help setting up a chief of staff, follow these steps in order. Ask one question at a time and wait for each answer. Never install, connect or schedule anything without a yes.

## 1. Pick the folder

Work in a new, empty, private folder, such as `~/chief-of-staff`. If this session is running inside an existing project, or inside a copy of this repository, help the person make a new folder and open a session there. Two chiefs of staff would message the same agents, so if they already have one, adapt it instead.

## 2. Install the skill

Show the command for their client from the [README](README.md#install-by-hand) and run it if they agree. Then ask whether they want the two optional skills:

- **realign** clears up what is confusing about how you work together.
- **offload** finds the next thing you could take off their plate.

If skills do not load until the next session, keep going by reading [SKILL.md](SKILL.md) directly.

## 3. Interview them

Follow "Start with the person" in [SKILL.md](SKILL.md). By the end you need answers to five things:

1. **Reach.** How should you talk to their other agents? For example a Slack connection for agents in the cloud, or a terminal workspace such as Herdr for sessions on their own machine or a server. Check that the route works before relying on it. "None yet" is fine.
2. **Heartbeat.** How often should you wake up and check, and how much less often overnight?
3. **Places to check.** Slack, email, meeting notes, or only what they paste in.
4. **Rules.** What you may do alone, what you must ask about first, and what you must leave alone.
5. **Board.** Where decisions should wait for them.

Say the arrangement back in their words and get a yes before saving it.

## 4. Make the files

Run `python3 "<skill-dir>/scripts/inbox.py" init "<folder>"`. It creates only what is missing:

| File | What it holds |
|---|---|
| `AGENTS.md` | What this folder is, and that you own it |
| `CLAUDE.md` | Points Claude Code at `AGENTS.md` |
| `profile.md` | Their goals, sources, hours and preferences |
| `delegation.md` | What you may do alone and what needs a yes |
| `board.json` | Every open decision and task |
| `log.md` | What happened at each check |

Fill in `profile.md` and `delegation.md` from the interview. Show them `AGENTS.md` and explain it: you may add, change, move or remove anything in this folder without asking. That covers this folder only. Everything outside it follows `delegation.md`, and changing `delegation.md` to give yourself more freedom always needs their yes.

## 5. Set up the board

- **Claude Code:** offer the [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board) mod, which shows the board beside the chat.
- **Codex, or without the mod:** render the board as a page they open in a browser window. It is a snapshot. They copy an answer from the page and paste it into the chat, and reopen the page after changes.

Put one real item on the board and have them answer it, so they see the whole loop once.

## 6. Turn on the heartbeat

Do one check by hand first and show them the result. Once they are happy with it, offer to schedule it. Every 30 minutes in working hours and every hour overnight is a good start.

Use the scheduler their client provides, and look for an existing schedule first. Where the client allows it, do the reading in a subagent on a cheaper model. Then confirm the schedule is really there and tell them the next run time. If there is no scheduler, say so and give them a sentence to paste when they want a check.

## 7. Pick the model

Offer a strong model for the main session, since it makes the judgment calls. In December 2026 that means Fable 5.2 in Claude Code or GPT-6.3 Astra in Codex. Check whether something newer is available to them, and mention cost.

## 8. Finish

Tell them in a few lines: what you will check and when, what you will do alone, what you will ask about, and where the board is. Suggest running realign after a few days and offload once a week.
