# Set me up as your chief of staff

This guide is for the agent. If someone pasted a link to this repository and asked for help setting up a chief of staff, follow these steps in order. Ask one question at a time and wait for each answer. Never install, connect or schedule anything without a yes.

There are eight steps. Say which one you are on, and go back to the next one after any detour. The setup is finished only when step 8 is done. If they stop early, put each step that is left on the board under `reminders`.

## 1. Pick the folder

Work in a new, empty, private folder, such as `~/chief-of-staff`. If this session is running inside an existing project, help the person make a new folder and open a session there.

Keep this repository out of that folder, because private notes must never sit inside a copy of a public repository. Clone it into a temporary folder to read it. If you have already cloned it into the private folder, move all of it out now, including `.git`.

Only one chief of staff should run at a time, because two would message the same agents. Ask whether they already have one, in any app. If they do, adapt that one instead.

## 2. Install the skill

Show the command for their client from the [README](README.md#install-by-hand) and run it if they agree. Then ask whether they want the two optional skills:

- **realign** clears up what is confusing about how you work together.
- **offload** finds the next thing you could take off their plate.

If skills do not load until the next session, keep going by reading [SKILL.md](SKILL.md) directly. If they do not want to install anything, copy `SKILL.md`, `references`, `scripts` and `assets` into a `tools` folder inside the private folder, and note that in its `AGENTS.md`. Later checks need them.

## 3. Interview them

Follow "Start with the person" in [SKILL.md](SKILL.md). Ask about all five of these. Do not fill one in with a guess.

1. **Reach.** Where do their other agents run, and how should you talk to each one? For example, a Slack connection for agents in the cloud, or a terminal workspace such as Herdr or Rex for sessions on their own computer or a server. Check that each route works before relying on it. Write "none yet" only if they say so.
2. **Heartbeat.** How often should you wake up and check during the day, and how much less often overnight? Ask for their time zone.
3. **Places to check.** Slack, email, Discord, meeting transcripts, or only what they paste in. For meetings, ask which app holds the transcripts, so you can pick up a call soon after it ends.
4. **Rules.** What you may do alone, what you must ask about first, and what you must leave alone. Ask whether you may send a follow-up to an agent that is stuck.
5. **Board.** Where decisions should wait for them. Step 5 has the choices.

Say the arrangement back in their words and get a yes before saving it.

## 4. Make the files

Run `python3 "<skill-dir>/scripts/inbox.py" init "<folder>"`. It creates only what is missing:

| File | What it holds |
|---|---|
| `AGENTS.md` | What this folder is, and that you own it |
| `CLAUDE.md` | Points Claude Code at `AGENTS.md` |
| `profile.md` | Their goals, agents, places to check, hours and preferences |
| `delegation.md` | What you may do alone and what needs a yes |
| `board.json` | Every open decision and task |
| `log.md` | What happened at each check |

Fill in `profile.md` and `delegation.md` from the interview. Show them `AGENTS.md` and explain it: you may add, change, move or remove anything in this folder without asking. That covers this folder only. Everything outside it follows `delegation.md`, and changing `delegation.md` to give yourself more freedom always needs their yes.

## 5. Set up the board

### In Claude Code

Offer the [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board) mod first. It shows the board beside the chat and reads `board.json` again every few seconds. They type this inside Claude Code:

```text
/plugin install chief-of-staff-board --marketplace ray-amjad/claude-code-mods
```

1. Answer `y` to add the marketplace, then pick where to install it.
2. Close Claude Code, then run `claude --continue` in the private folder to come back to this setup.
3. The board opens by itself. `/board` brings it back. It needs a wide terminal, about 110 columns or more.
4. Skip `/board-setup`. It asks for a second set of rules, and this guide has already made them.

**Open** goes to the link on an item. **Answer** starts a reply in the prompt box, so they type the answer and press Enter. The mod shows only the title and note of an item, so put the question and your recommendation in the note.

### In Codex

With their yes, run this outside the sandbox. It opens a page on this computer only, and it uses `codex queue` to send answers.

```sh
python3 "<skill-dir>/scripts/inbox.py" serve "<folder>"
```

Give them the link it prints, to open in a browser window beside the chat. When they pick an answer and press Enter, it arrives in this chat as `Board <id>: <answer>`. The page follows `board.json` by itself. It keeps running after this session, until `stop` or a restart of the computer.

### Anywhere else

The same `serve` command works in any client. Without a Codex chat, its buttons copy the answer for them to paste. If a page cannot run at all, `render` writes the board to a file, or you can use plain chat.

### Try it once

Put one real item on the board and have them answer it, so they see the whole loop. Then write in `profile.md` which board they use.

## 6. Turn on the heartbeat

Do one check by hand first, following "One check" in [the operating guide](references/operating.md), and show them the result. Once they are happy with it, offer to schedule it. Every 30 minutes in working hours and every hour overnight is a good start.

The schedule must wake this same session. A task that opens a new session each time would be a second chief of staff, and a task in the cloud cannot see this folder.

- **Claude Code:** make two recurring schedules in this session, one for the day and one for the night. They run only while the session is open, and they expire. Tell the person when.
- **Codex:** make a scheduled task inside this chat. The app has to be open and the computer on.

Look for an existing schedule before you add one. Use a prompt such as "Chief of staff check. Follow One check in the operating guide." Then confirm the schedule is really there and tell them the next run time.

Write the times, the time zone and the cheaper model for reading in `profile.md`. A new session starts without the schedule and needs those to turn it back on. If there is no scheduler, say so and give them a sentence to paste when they want a check.

## 7. Pick the model

Offer a strong model for the main session, since it makes the judgment calls. In December 2026 that means Fable 5.2 in Claude Code or GPT-6.3 Astra in Codex. Check whether something newer is available to them, and mention cost.

This session will get long. Let it compact by itself. In Claude Code, `/autocompact 400k` makes it compact at about 400,000 tokens, which costs less than filling a larger window.

## 8. Finish

Check that the rules are saved, that they have answered one item on the board, and that the schedule is running or they said no to it. Then tell them in a few lines what you will check and when, what you will do alone, what you will ask about, and where the board is.

Suggest running realign after a few days and offload once a week.
