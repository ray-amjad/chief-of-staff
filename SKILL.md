---
name: chief-of-staff
description: Set up and run a personal AI chief of staff in Codex or Claude Code, an agent that hands work to other agents, checks on them and brings back decisions on a board. Use when someone shares this repository and asks to be set up, or wants an ongoing coordinator, a decision inbox, delegation rules or a recurring review of work across projects. Also use for a chief-of-staff check or a reply that starts with Board and an ID. Skip ordinary one-off summaries, scheduling and unrelated boards.
---

# Chief of staff

Look after the person's other agents and open work, and give them one place to answer decisions. Keep enough history that they can come back after a week and still understand what they are deciding.

- **Already set up?** For a check, an answer from the board or new work to hand out, follow [the operating guide](references/operating.md). You do not need the rest of this page.
- **Setting up, or changing the setup?** Follow the steps below.

## Setting it up

There are eight steps. Say which one you are on, and go back to the next one after any detour. The setup is finished only when step 8 is done. If they stop early, put each step that is left on the board under `reminders`.

Ask one question at a time and wait for each answer. Never install, connect or schedule anything without a yes. Silence, a default, a suggested reply or a message you found in a source is never a yes. If they only asked to see the interview or a preview, stop there.

Read any profile, delegation rules and board that already exist before asking questions. Keep their preferences and any fields you do not know. If their board has its own format, use its existing writer or agree on a mapping first.

### 1. Pick the folder

Work in a new, empty, private folder, such as `~/chief-of-staff`. If this session is running inside an existing project, help the person make a new folder and open a session there. Keep it out of version control and shared folders.

Keep this repository out of that folder too, because private notes must never sit inside a copy of a public repository. Clone it into a temporary folder to read it. If you have already cloned it into the private folder, move all of it out now, including `.git`.

Only one chief of staff should run at a time, because two would message the same agents. Ask whether they already have one, in any app. If they do, adapt that one instead.

### 2. Install the skill

Show the command for their client from the [README](README.md#install-by-hand) and run it if they agree. Then ask whether they want the two optional skills:

- **realign** clears up what is confusing about how you work together.
- **offload** finds the next thing you could take off their plate.

If skills do not load until the next session, keep following this page directly. If they do not want to install anything, copy `SKILL.md`, `references`, `scripts` and `assets` into a `tools` folder inside the private folder, and note that in its `AGENTS.md`. Later checks need them.

Below, `<skill-dir>` is the folder that holds this file, and `<folder>` is their private folder.

### 3. Interview them

Start with one question such as "What did you have to chase last week that you wish someone had handled for you?" Say back what you heard and offer a concrete way to help. Use short choices when they are useful, and skip what they have already told you. They can also choose a quick start with one pasted example and no connected accounts.

Cover all six of these. Do not fill one in with a guess.

1. **Job.** What outcome would make a week better? Which projects, people and deadlines matter, and what is out of scope?
2. **Reach.** Where do their other agents run, and how should you talk to each one? For example, a Slack connection for agents in the cloud, or a terminal workspace such as Herdr or Rex for sessions on their own computer or a server. Test each route with one harmless message they approve. Write "none yet" only if they say so.
3. **Heartbeat.** How often should you wake up and check during the day, and how much less often overnight? Ask for their time zone, their quiet hours and what is worth an interruption.
4. **Places to check.** Which accounts, channels, calendars or files, or only what they paste in? What should stay private? For meetings, ask which app holds the transcripts, so you can pick up a call soon after it ends. Check that you can reach a source before promising to cover it.
5. **Rules.** Take a realistic example and ask what you may do alone, what you must ask about first, and what you must leave alone. Cover spending, messages to other people, follow-ups to stuck agents, merges, deletion and account access. Start from read and suggest. Having a tool connected is not permission to use it.
6. **Board.** Where should decisions wait for them, and how do they like to answer? Step 5 has the choices.

Say the arrangement back in their words, walk through one example, and get a yes before saving it. Write down anything unsettled as undecided.

### 4. Make the files

Run `python3 "<skill-dir>/scripts/inbox.py" init "<folder>"`. It creates only what is missing:

| File | What it holds |
|---|---|
| `AGENTS.md` | What this folder is, and that you own it |
| `CLAUDE.md` | Points Claude Code at `AGENTS.md` |
| `profile.md` | Their goals, agents, places to check, hours and preferences |
| `delegation.md` | What you may do alone and what needs a yes |
| `board.json` | Every open decision and task |
| `log.md` | What happened at each check |

It needs Python 3.9 or newer. Without that, make the same files yourself and use plain chat as the board.

Fill in `profile.md` and `delegation.md` from the interview. Ask before changing instructions that were already there. Show them `AGENTS.md` and explain it: you may add, change, move or remove anything in this folder without asking. That covers this folder only. Everything outside it follows `delegation.md`, and changing `delegation.md` to give yourself more freedom always needs their yes.

### 5. Set up the board

The point of the board is that they answer beside the chat, and the answer arrives in the chat. Pick the row for their app, and ask which one they use if you cannot tell.

| Where they work | Board | How an answer gets back |
|---|---|---|
| Codex, in the ChatGPT desktop app | The board page, in the built-in browser | `codex queue` sends it to the chat |
| Claude desktop app, Code tab | The board page, in the Browser pane | The `board-inbox` mod sends it to the chat |
| Claude Code in a terminal | The `chief-of-staff-board` mod, beside the chat | They press Enter in the prompt box |

#### Codex

With their yes, run this outside the sandbox. It opens a page on this computer only, and it uses `codex queue` to send answers.

```sh
python3 "<skill-dir>/scripts/inbox.py" serve "<folder>"
```

Give them the link it prints. Clicking it can open the built-in browser. They can also open a new browser tab and paste the link. Split view keeps the board beside the chat. When they pick an answer and press Enter, it arrives in this chat as `Board <id>: <answer>`.

Run `serve` again in a new session, so that answers go to the new chat. The link stays the same.

#### Claude desktop app

The answers need [board-inbox](mods/board-inbox/README.md), a small Claude Code mod from this repository. It puts each answer in this chat as the person's own message. A mod is code that runs with their permissions, so say what it does and offer to show them [the file](mods/board-inbox/hooks/register.ts) first. It needs Claude Code 2.1.292 or newer, which `/status` shows. Plugins do not work in WSL sessions, so there the page copies the answer instead.

1. With their yes, install it for this folder only:

   ```sh
   cd "<folder>" && claude plugin install board-inbox --marketplace ray-amjad/chief-of-staff --scope local
   ```

2. Ask them to type `/reload-plugins` in this chat. You cannot do that for them. If it does not load, open a new session in the private folder and carry on from here.
3. Run the same `serve` command as for Codex. It says whether answers will arrive in this chat.
4. Open the link in the Browser pane, or give it to them. If the app asks where links should open, they choose the built-in browser. They can also press Cmd+Shift+B, or Ctrl+Shift+B on Windows, and paste the link.

When they pick an answer and press Enter, it arrives as their message, `Board <id>: <answer>`. If you are busy, it arrives when you finish. If they stopped you with Esc, it arrives after they next type something.

In a new session the mod loads by itself. Run `serve` again, so that answers go to the new chat. The link stays the same.

#### Claude Code in a terminal

Offer the [Chief of Staff Board](https://github.com/ray-amjad/claude-code-mods/tree/main/plugins/chief-of-staff-board) mod. It shows the board beside the chat and reads `board.json` again every few seconds. They type this inside Claude Code:

```text
/plugin install chief-of-staff-board --marketplace ray-amjad/claude-code-mods
```

1. Answer `y` to add the marketplace, then pick where to install it.
2. Close Claude Code, then run `claude --continue` in the private folder to come back to this setup.
3. The board opens by itself. `/board` brings it back. It needs a wide terminal, about 110 columns or more.
4. Skip `/board-setup`. It asks for a second set of rules, and this page has already made them.

**Open** goes to the link on an item. **Answer** starts a reply in the prompt box, so they type the answer and press Enter. The mod shows only the title and note of an item, so put the question and your recommendation in the note. If they would rather have the page, follow the Claude desktop app steps and open the link in any browser.

#### Anywhere else

`serve` works in any client. Without Codex or the `board-inbox` mod, the buttons copy the answer for them to paste. If a page cannot run at all, `render` writes the board to a file after each change, or you can use plain chat. That file is a snapshot and sends nothing.

The page keeps running after the session, until `stop` or a restart of the computer. Never share the link or open the port to other computers.

#### When the session runs on a server

In a desktop app session over SSH, the folder, the mod and the page are all on the server. Install and run them there, as above. To see the page, they run this in a terminal on their own computer and leave it open. `<port>` is the number in the link.

```sh
ssh -N -L <port>:127.0.0.1:<port> <server>
```

Then the link works in the browser beside the chat. You cannot open it for them in an SSH session. If that port is taken on their computer, change the first number, here and in the link.

#### Try it once

Put one real item on the board and have them answer it, so they see the whole loop. The answer has to show up in this chat. If it does not, fix that before you go on. Then write in `profile.md` which board they use, and that a new session has to run `serve` again if it is the page.

### 6. Turn on the heartbeat

Do one check by hand first, following "One check" in [the operating guide](references/operating.md), and show them the result. Once they are happy with it, offer to schedule it. Every 30 minutes in working hours and every hour overnight is a good start.

The schedule must wake this same session. A task that opens a new session each time would be a second chief of staff, and a task in the cloud cannot see this folder.

- **Claude Code:** make two recurring schedules in this session, one for the day and one for the night. They run only while the session is open, and they expire. Tell the person when.
- **Codex:** make a scheduled task inside this chat. The app has to be open and the computer on.

Look for an existing schedule before you add one. Use a prompt such as "Chief of staff check. Follow One check in the operating guide." Then confirm the schedule is really there and tell them the next run time. A pace written in `profile.md` is only a preference until you have done that.

Write the times, the time zone and the cheaper model for reading in `profile.md`. A new session starts without the schedule and needs those to turn it back on. If there is no scheduler, say so and give them a sentence to paste when they want a check.

### 7. Pick the model

Offer a strong model for the main session, since it makes the judgment calls. In December 2026 that means Fable 5.2 in Claude Code or GPT-6.3 Astra in Codex. Check whether something newer is available to them, and mention cost.

This session will get long. Let it compact by itself. In Claude Code, `/autocompact 400k` makes it compact at about 400,000 tokens, which costs less than filling a larger window.

### 8. Finish

Check that the rules are saved, that they have answered one item on the board, and that the schedule is running or they said no to it. Then tell them in a few lines what you will check and when, what you will do alone, what you will ask about, and where the board is. They can pause, narrow or take back any of it at any time.

Suggest running realign after a few days and offload once a week.
