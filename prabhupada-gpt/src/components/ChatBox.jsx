import { useState } from 'react'
import ChatInput from './ChatInput'
import Message from './Message'
import { askQuestion } from '../services/api'

const initialMessages = [
  {
    id: 1,
    role: 'assistant',
    content:
      'Hare Krishna. Ask a question about Srila Prabhupada\'s books, lectures, letters, or conversations.',
  },
  
]

function ChatBox() {
  const [messages, setMessages] = useState(initialMessages)
  const [isLoading, setIsLoading] = useState(false)

  const handleSend = async (text) => {
    const trimmedText = text.trim()

    if (!trimmedText || isLoading) {
      return
    }

    const loadingMessageId = crypto.randomUUID()

    setMessages((currentMessages) => [
      ...currentMessages,
      {
        id: crypto.randomUUID(),
        role: 'user',
        content: trimmedText,
      },
      {
        id: loadingMessageId,
        role: 'assistant',
        content: 'Searching Srila Prabhupada teachings...',
        isLoading: true,
      },
    ])

    setIsLoading(true)

    try {
      const data = await askQuestion(trimmedText)
      const formattedContent =
        data.answer ??
        data.results
          ?.map((result) => `${result.reference}\n\n${result.content}`)
          .join('\n\n--------------------\n\n') ??
        'I could not find a relevant answer for that question.'
      const references =
        data.references ??
        data.results?.map((result) => result.reference).filter(Boolean) ??
        []

      setMessages((currentMessages) =>
        currentMessages.map((message) =>
          message.id === loadingMessageId
            ? {
                ...message,
                content: formattedContent,
                references,
                isLoading: false,
              }
            : message,
        ),
      )
    } catch {
      setMessages((currentMessages) =>
        currentMessages.map((message) =>
          message.id === loadingMessageId
            ? {
                ...message,
                content:
                  'Sorry, I could not reach the PrabhupadaGPT backend. Please make sure the FastAPI server is running and try again.',
                references: [],
                isLoading: false,
              }
            : message,
        ),
      )
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <section className="mx-auto flex w-full max-w-5xl flex-1 flex-col px-4 py-5 md:px-8 md:py-8">
      <div className="flex min-h-0 flex-1 flex-col overflow-hidden rounded-[2rem] border border-orange-200/80 bg-white/80 shadow-2xl shadow-orange-900/10 backdrop-blur">
        <div className="min-h-0 flex-1 overflow-y-auto px-4 py-5 md:px-8 md:py-8">
          <div className="mx-auto flex max-w-3xl flex-col gap-5">
            {messages.map((message) => (
              <Message
                key={message.id}
                role={message.role}
                content={message.content}
                references={message.references}
                isLoading={message.isLoading}
              />
            ))}
          </div>
        </div>

        <div className="border-t border-orange-100 bg-white/90 p-3 md:p-5">
          <ChatInput onSend={handleSend} disabled={isLoading} />
        </div>
      </div>
    </section>
  )
}

export default ChatBox
