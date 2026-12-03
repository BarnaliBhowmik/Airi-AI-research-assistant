import { useNavigate } from 'react-router-dom'
import { ArrowLeft, Mail, Lock, User, Phone } from 'lucide-react'

function Signup() {
  const navigate = useNavigate()

  return (
    <main className="min-h-screen bg-[#0b1730] flex items-center justify-center px-5 py-10">
      <div className="w-full max-w-md">

        <button 
          onClick={() => navigate('/')}
          className="flex items-center gap-2 text-slate-400 hover:text-white transition mb-8"
        >
          <ArrowLeft size={18} />
          Back to home
        </button>

        <div className="rounded-3xl border border-white/10 bg-white/[0.06] backdrop-blur-sm p-8 shadow-2xl">
          <h1 className="text-3xl font-bold text-white">
            Create your account
          </h1>

          <p className="text-slate-400 mt-2 mb-8">
            Start your research journey with Airi.
          </p>

          <form className="space-y-5">

            <div>
              <label className="block text-sm text-slate-300 mb-2">
                Username
              </label>
              <div className="flex items-center gap-3 rounded-xl border border-white/10 bg-white/5 px-4">
                <User size={18} className="text-slate-400" />
                <input
                  type="text"
                  placeholder="Enter your username"
                  className="w-full bg-transparent py-3.5 text-white outline-none placeholder:text-slate-500"
                />
              </div>
            </div>

            <div>
              <label className="block text-sm text-slate-300 mb-2">
                Email address
              </label>
              <div className="flex items-center gap-3 rounded-xl border border-white/10 bg-white/5 px-4">
                <Mail size={18} className="text-slate-400" />
                <input
                  type="email"
                  placeholder="you@example.com"
                  className="w-full bg-transparent py-3.5 text-white outline-none placeholder:text-slate-500"
                />
              </div>
            </div>

            <div>
              <label className="block text-sm text-slate-300 mb-2">
                Phone number
              </label>
              <div className="flex items-center gap-3 rounded-xl border border-white/10 bg-white/5 px-4">
                <Phone size={18} className="text-slate-400" />
                <input
                  type="tel"
                  placeholder="Enter your phone number"
                  className="w-full bg-transparent py-3.5 text-white outline-none placeholder:text-slate-500"
                />
              </div>
            </div>

            <div>
              <label className="block text-sm text-slate-300 mb-2">
                Password
              </label>
              <div className="flex items-center gap-3 rounded-xl border border-white/10 bg-white/5 px-4">
                <Lock size={18} className="text-slate-400" />
                <input
                  type="password"
                  placeholder="Create a password"
                  className="w-full bg-transparent py-3.5 text-white outline-none placeholder:text-slate-500"
                />
              </div>
            </div>

            <button
              type="submit"
              className="w-full rounded-xl bg-blue-600 py-3.5 font-semibold text-white hover:bg-blue-500 transition shadow-lg shadow-blue-900/30"
            >
              Create Account
            </button>

          </form>

          <p className="text-center text-sm text-slate-400 mt-7">
            Already have an account?{' '}
            <button
                type="button"
                onClick={() => navigate('/login')}
                className="text-blue-400 font-medium hover:text-blue-300"
            >
                Log in
            </button>
          </p>
        </div>

      </div>
    </main>
  )
}

export default Signup
