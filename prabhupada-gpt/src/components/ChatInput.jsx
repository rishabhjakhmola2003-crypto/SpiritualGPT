import { useState } from 'react'

function ChatInput({ onSend, disabled = false }) {
  const [value, setValue] = useState('')

  const handleSubmit = (event) => {
    event.preventDefault()
    const trimmedValue = value.trim()

    if (!trimmedValue || disabled) {
      return
    }

    onSend(trimmedValue)
    setValue('')
  }

  return (
    <form
      className="mx-auto flex max-w-3xl items-end gap-2 rounded-3xl border border-orange-200 bg-white p-2 shadow-lg shadow-orange-900/10 focus-within:border-orange-400 focus-within:ring-4 focus-within:ring-orange-100"
      onSubmit={handleSubmit}
    >
      <label htmlFor="chat-message" className="sr-only">
        Ask a question
      </label>
      <textarea
        id="chat-message"
        className="max-h-32 min-h-12 flex-1 resize-none bg-transparent px-4 py-3 text-sm leading-6 text-stone-900 outline-none placeholder:text-stone-400 md:text-base"
        placeholder="Ask about a verse, lecture, or teaching..."
        rows="1"
        value={value}
        disabled={disabled}
        onChange={(event) => setValue(event.target.value)}
        onKeyDown={(event) => {
          if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault()
            handleSubmit(event)
          }
        }}
      />
      <button
        type="submit"
        className="flex h-12 shrink-0 items-center justify-center rounded-full bg-orange-500 px-5 text-sm font-semibold text-white shadow-md shadow-orange-500/25 transition hover:bg-orange-600 focus:outline-none focus:ring-4 focus:ring-orange-200 disabled:cursor-not-allowed disabled:bg-orange-200 md:px-6"
        disabled={!value.trim() || disabled}
        aria-label="Send message"
      >
        Send
      </button>
    </form>
  )
}

export default ChatInput
