
import {
  Brain,
  Plus,
  Bell,
  FolderOpen,
  MessageSquare,
  Upload,
  Settings,
  ChevronDown,
  Send,
  Paperclip,
  FileText,
  Sparkles,
  PanelLeftClose,
} from 'lucide-react'

function Workspace() {
  return (
    <div className="min-h-screen bg-[#f8fafc] text-slate-800 flex">

      {/* LEFT SIDEBAR */}
      <aside className="w-64 bg-[#0b1730] text-white flex flex-col px-5 py-6">

        {/* Brand */}
        <div className="flex items-center gap-3 mb-10">
          <div className="w-11 h-11 rounded-xl bg-white/10 flex items-center justify-center overflow-hidden">
            <img
                src="/assets/airi_mascot.png"
                alt="Airi mascot"
                className="w-full h-full object-contain"
            />
            </div>
          <div>
            <h1 className="text-xl font-bold">Airi</h1>
            <p className="text-xs text-slate-400">Research Assistant</p>
          </div>
        </div>

        {/* New chat */}
        <button className="flex items-center justify-center gap-2 w-full rounded-xl bg-blue-600 hover:bg-blue-500 py-3 font-medium transition mb-8">
          <Plus size={18} />
          New Chat
        </button>

        {/* Navigation */}
        <p className="text-xs uppercase tracking-widest text-slate-500 mb-4">
          Workspace
        </p>

        <nav className="space-y-2">
          <button className="flex items-center gap-3 w-full rounded-lg bg-white/10 px-3 py-3 text-sm text-white">
            <MessageSquare size={18} />
            Discussions
          </button>

          <button className="flex items-center gap-3 w-full rounded-lg px-3 py-3 text-sm text-slate-400 hover:bg-white/5 hover:text-white transition">
            <FolderOpen size={18} />
            File Manager
          </button>

          <button className="flex items-center gap-3 w-full rounded-lg px-3 py-3 text-sm text-slate-400 hover:bg-white/5 hover:text-white transition">
            <Bell size={18} />
            Notifications
          </button>
        </nav>

        {/* Upload section */}
        <div className="mt-10">
          <p className="text-xs uppercase tracking-widest text-slate-500 mb-4">
            Your Library
          </p>

          <button className="flex items-center gap-3 w-full rounded-lg border border-dashed border-slate-600 px-3 py-4 text-sm text-slate-400 hover:border-blue-400 hover:text-white transition">
            <Upload size={18} />
            Upload document
          </button>
        </div>

        {/* Account */}
        <div className="mt-auto border-t border-white/10 pt-5">
          <button className="flex items-center gap-3 w-full text-left">
            <div className="w-10 h-10 rounded-full bg-blue-500/20 text-blue-300 flex items-center justify-center font-semibold">
              B
            </div>
            <div className="flex-1">
              <p className="text-sm font-medium">Your Account</p>
              <p className="text-xs text-slate-400">Researcher</p>
            </div>
            <Settings size={18} className="text-slate-400" />
          </button>
        </div>

      </aside>

      {/* MAIN CONTENT */}
      <main className="flex-1 min-w-0 flex flex-col">

        {/* TOP HEADER */}
        <header className="h-20 bg-white border-b border-slate-200 flex items-center justify-between px-8">

          <div className="flex items-center gap-3">
            <button className="text-slate-400 hover:text-slate-700">
              <PanelLeftClose size={20} />
            </button>

            <div>
              <h2 className="font-semibold text-slate-800">
                Research Workspace
              </h2>
              <p className="text-xs text-slate-400">
                Your intelligent research environment
              </p>
            </div>
          </div>

          <div className="flex items-center gap-5">
            <div className="flex items-center gap-2 text-sm text-emerald-600">
              <span className="w-2 h-2 rounded-full bg-emerald-500" />
              Airi Online
            </div>

            <button className="flex items-center gap-2">
              <div className="w-9 h-9 rounded-full bg-blue-100 text-blue-700 flex items-center justify-center font-semibold">
                B
              </div>
              <ChevronDown size={16} className="text-slate-400" />
            </button>
          </div>

        </header>

        {/* CHAT AREA */}
        <section className="flex-1 overflow-y-auto px-6 py-12">

          <div className="max-w-3xl mx-auto">

            {/* Welcome */}
            <div className="text-center mb-12">
              <div className="w-16 h-16 mx-auto rounded-2xl bg-blue-100 text-blue-600 flex items-center justify-center mb-6">
                <Sparkles size={30} />
              </div>

              <h1 className="text-3xl font-bold text-slate-800">
                What are we researching today?
              </h1>

              <p className="text-slate-500 mt-3">
                Upload a research paper or ask Airi anything about your research.
              </p>
            </div>

            {/* Suggested questions */}
            <div className="grid sm:grid-cols-2 gap-4 mb-12">

              <button className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition">
                <FileText size={20} className="text-blue-600 mb-3" />
                <h3 className="font-semibold text-sm">
                  Summarize a research paper
                </h3>
                <p className="text-xs text-slate-400 mt-2">
                  Understand the key findings and contributions.
                </p>
              </button>

              <button className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition">
                <Brain size={20} className="text-purple-600 mb-3" />
                <h3 className="font-semibold text-sm">
                  Explain complex concepts
                </h3>
                <p className="text-xs text-slate-400 mt-2">
                  Break down difficult research ideas.
                </p>
              </button>

              <button className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition">
                <MessageSquare size={20} className="text-emerald-600 mb-3" />
                <h3 className="font-semibold text-sm">
                  Ask questions about a paper
                </h3>
                <p className="text-xs text-slate-400 mt-2">
                  Get answers grounded in your documents.
                </p>
              </button>

              <button className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition">
                <Sparkles size={20} className="text-orange-500 mb-3" />
                <h3 className="font-semibold text-sm">
                  Explore research directions
                </h3>
                <p className="text-xs text-slate-400 mt-2">
                  Discover ideas for your next project.
                </p>
              </button>

            </div>

          </div>

        </section>

        {/* MESSAGE COMPOSER */}
        <footer className="bg-white border-t border-slate-200 px-6 py-5">

          <div className="max-w-3xl mx-auto">
            <div className="flex items-end gap-3 border border-slate-200 rounded-2xl bg-slate-50 p-3 focus-within:border-blue-400 transition">

              <button className="p-2 text-slate-400 hover:text-blue-600">
                <Paperclip size={20} />
              </button>

              <textarea
                rows="1"
                placeholder="Ask Airi about your research..."
                className="flex-1 resize-none bg-transparent outline-none text-sm py-2 text-slate-700 placeholder:text-slate-400"
              />

              <button className="p-3 rounded-xl bg-blue-600 text-white hover:bg-blue-500 transition">
                <Send size={18} />
              </button>

            </div>

            <p className="text-center text-xs text-slate-400 mt-3">
              Airi can make mistakes. Verify important research findings with original sources.
            </p>
          </div>

        </footer>

      </main>

    </div>
  )
}

export default Workspace
