import Workspace from './pages/Workspace'
import { BrowserRouter, Routes, Route, useNavigate } from 'react-router-dom'
import Signup from './pages/Signup'
import Login from './pages/Login'

function Welcome() {
  const navigate = useNavigate()

  return (
    <main className="min-h-screen bg-[#0b1730] text-white flex items-center justify-center px-6 py-12">
      <div className="w-full max-w-6xl grid md:grid-cols-2 items-center gap-12">

        {/* Left section */}
        <section className="text-center md:text-left">
          <p className="text-blue-400 font-medium tracking-[0.2em] uppercase text-sm mb-5">
            AI-Powered Research
          </p>

          <h1 className="text-5xl md:text-6xl font-bold leading-tight">
            Research smarter.
            <span className="block text-blue-400 mt-2">
              Understand deeper.
            </span>
          </h1>

          <p className="mt-7 text-slate-300 text-lg leading-relaxed max-w-lg mx-auto md:mx-0">
            Your intelligent research companion. Explore papers,
            understand complex ideas, and discover insights with AI.
          </p>

          <div className="flex flex-wrap gap-4 justify-center md:justify-start mt-10">
            <button
              onClick={() => navigate('/signup')}
              className="px-8 py-3.5 rounded-xl bg-blue-600 hover:bg-blue-500 transition font-semibold shadow-lg shadow-blue-900/30"
            >
              Get Started
            </button>

            <button
              onClick={() => navigate('/login')}
              className="px-8 py-3.5 rounded-xl border border-slate-500 hover:border-blue-400 hover:bg-white/5 transition font-semibold"
            >
              Log In
            </button>
          </div>
        </section>

        {/* Right section */}
        <section className="flex justify-center items-center">
          <div className="relative w-full max-w-md">
            <div className="absolute inset-8 bg-blue-500/20 blur-3xl rounded-full" />

            <div className="relative rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-sm p-8 flex items-center justify-center min-h-[420px]">
              <img
                src="/assets/airi_mascot.png"
                alt="Airi mascot"
                className="w-full max-w-[320px] h-auto object-contain"
              />
            </div>
          </div>
        </section>

      </div>
    </main>
  )
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Welcome />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login />} />
        <Route path="/workspace" element={<Workspace />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
