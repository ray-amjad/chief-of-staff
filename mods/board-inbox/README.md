# board-inbox

A small Claude Code mod for the chief of staff board. You press Enter on the board page, and your answer appears in the chat as your own message.

Codex does not need it. There, the board page uses `codex queue`.

## Install

Your chief of staff does this with you in [step 5 of the setup](../../SKILL.md#5-set-up-the-board). By hand, in your private folder:

```sh
claude plugin install board-inbox --marketplace ray-amjad/chief-of-staff --scope local
```

Then type `/reload-plugins` in the chat, and ask it to run `serve` again.

## How it works

1. `inbox.py serve` saves the ID of the chat that ran it in `.board-server.json`.
2. The board page saves each answer as a file in `.board-answers`.
3. Every two seconds the mod looks for new files. If this is the right chat, it sends them as your message and then removes them.

Only the chat that ran `serve` last gets the answers. If the chat is busy, closed or stopped with Esc, they wait in the folder. The mod reads and writes only those files and `.board-listener` in your private folder, and it makes no network requests.
