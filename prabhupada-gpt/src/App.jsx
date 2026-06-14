import './App.css'
import ChatBox from './components/ChatBox'
import prabhupadaImage from './assets/prabhupada.jpg'

function App() {
  return (
    <main className="min-h-screen bg-stone-50 text-stone-950">
      <div className="flex min-h-screen flex-col bg-[radial-gradient(circle_at_top,_rgba(251,146,60,0.18),_transparent_34%),linear-gradient(180deg,_#fffaf2_0%,_#f8f5ef_55%,_#f5f0e8_100%)]">
        <header className="border-b border-orange-200/70 bg-white/65 px-5 py-5 backdrop-blur md:px-8">
          <div className="mx-auto flex w-full max-w-5xl flex-col items-center gap-2 text-center">
            <div className="flex items-center gap-3">
              <span className="flex h-20 w-20 items-center justify-center overflow-hidden rounded-full bg-orange-500 shadow-lg shadow-orange-500/20">
                <img
                  src={prabhupadaImage}
                  alt="Srila Prabhupada"
                  className="h-full w-full object-cover"
                />
              </span>
              <h1 className="text-3xl font-semibold tracking-tight text-stone-950 md:text-4xl">
                PrabhupadaGPT
              </h1>
            </div>
            <p className="max-w-2xl text-sm leading-6 text-stone-600 md:text-base">
              Ask questions from Srila Prabhupada&apos;s books and lectures
            </p>
          </div>
        </header>

        <ChatBox />
      </div>
    </main>
  )
}

export default App
