function Message({ role, content, references = [], isLoading = false }) {
  const isUser = role === 'user'

  return (
    <article
      className={`flex items-start gap-3 ${isUser ? 'flex-row-reverse' : ''}`}
    >
      <div
        className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-full text-sm font-semibold ${
          isUser
            ? 'bg-stone-900 text-white'
            : 'bg-orange-100 text-orange-800 ring-1 ring-orange-200'
        }`}
      >
        {isUser ? 'You' : 'PG'}
      </div>

      <div
        className={`max-w-[82%] rounded-2xl px-4 py-3 text-left text-sm leading-6 shadow-sm md:max-w-[72%] md:text-base ${
          isUser
            ? 'rounded-tr-md bg-orange-500 text-white shadow-orange-500/20'
            : 'rounded-tl-md border border-orange-100 bg-stone-50 text-stone-800'
        }`}
      >
        <p className={isLoading ? 'animate-pulse' : ''}>{content}</p>
        {!isUser && references.length > 0 && (
          <div className="mt-3 flex flex-wrap gap-2 border-t border-orange-100 pt-3">
            {references.map((reference) => (
              <span
                key={reference}
                className="rounded-full bg-orange-100 px-2.5 py-1 text-xs font-medium text-orange-800"
              >
                {reference}
              </span>
            ))}
          </div>
        )}
      </div>
    </article>
  )
}

export default Message
