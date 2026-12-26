import type { EngineInterface, Register } from 'claude-code'

// Puts answers from the board page into this chat as the person's own messages.
// The other half is scripts/inbox.py: `serve` saves which chat gets the answers,
// and the page saves each answer as a file. All of it is in the private folder.

const SERVER = '.board-server.json' // "claude" is the ID of the chat that gets the answers
const ANSWERS = '.board-answers' // one .txt file per answer, named by the time it was given
const LISTENER = '.board-listener' // rewritten while this chat listens, so the page can say so

async function getsAnswers($: EngineInterface, folder: string, chat: string): Promise<boolean> {
  try {
    return JSON.parse(await $.fs.read(`${folder}/${SERVER}`)).claude === chat
  } catch {
    return false // No board here yet.
  }
}

async function deliver($: EngineInterface, folder: string): Promise<void> {
  const inbox = `${folder}/${ANSWERS}`
  if (!(await $.fs.exists(inbox))) return
  const files = (await $.fs.list(inbox))
    .map(file => file.name)
    .filter(name => name.endsWith('.txt'))
    .sort()
    .map(name => `${inbox}/${name}`)
  if (files.length === 0) return

  const answers = await Promise.all(files.map(file => $.fs.read(file)))
  // This waits until the chat is free. After Esc it is refused until the person types
  // something, so an answer is only removed once it is really in the chat.
  const sent = await $.prompt.submit({ text: answers.join('\n\n'), asUser: true })
  if (sent.drop !== undefined) return
  for (const file of files) await $.fs.remove(file)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const result = await next(e)
    const folder = await $.session.root()
    let isDelivering = false

    $.clock.every(2000, async () => {
      const chat = await $.session.id()
      if (!(await getsAnswers($, folder, chat))) return
      await $.fs.write(`${folder}/${LISTENER}`, chat)
      if (isDelivering) return
      isDelivering = true
      try {
        await deliver($, folder)
      } finally {
        isDelivering = false
      }
    })

    return result
  })
}
