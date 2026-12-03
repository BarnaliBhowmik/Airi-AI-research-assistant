
import { useRef, useState } from 'react'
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
  FileText,
  Sparkles,
  PanelLeftClose,
} from 'lucide-react'

function Workspace() {
  const fileInputRef = useRef(null)

  const [uploading, setUploading] = useState(false)
  const [uploadMessage, setUploadMessage] = useState('')
  const [uploadError, setUploadError] = useState(false)
  const [uploadedFiles, setUploadedFiles] = useState([])

  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([])
  const [asking, setAsking] = useState(false)
  const [chatError, setChatError] = useState('')

  // --------------------------------------------------
  // Document upload handler
  // --------------------------------------------------
  const handleFileUpload = async (event) => {
    const file = event.target.files?.[0]

    if (!file) return

    const allowedTypes = ['application/pdf', 'text/plain']
    const allowedExtensions = ['.pdf', '.txt']
    const extension = file.name.toLowerCase().slice(file.name.lastIndexOf('.'))

    if (
      !allowedTypes.includes(file.type) &&
      !allowedExtensions.includes(extension)
    ) {
      setUploadError(true)
      setUploadMessage('Please select a PDF or TXT file.')
      event.target.value = ''
      return
    }

    const formData = new FormData()
    formData.append('file', file)

    setUploading(true)
    setUploadError(false)
    setUploadMessage('Uploading and indexing document...')

    try {
      const response = await fetch('/api/documents/upload', {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          data.detail || data.message || 'Document upload failed.'
        )
      }

      setUploadedFiles((previous) => [...previous, data])

      setUploadMessage(
        `Successfully uploaded ${data.filename} — ${data.chunks_indexed} chunks indexed.`
      )
    } catch (error) {
      setUploadError(true)
      setUploadMessage(
        error.message || 'Unable to upload document. Please try again.'
      )
    } finally {
      setUploading(false)
      event.target.value = ''
    }
  }

  // --------------------------------------------------
  // Research question handler
  // --------------------------------------------------
  const handleAskQuestion = async (event) => {
    event.preventDefault()

    const trimmedQuestion = question.trim()

    if (trimmedQuestion.length < 3 || asking) return

    setChatError('')
    setQuestion('')
    setAsking(true)

    setMessages((previous) => [
      ...previous,
      {
        role: 'user',
        content: trimmedQuestion,
      },
    ])

    try {
      const response = await fetch('/api/research/ask', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          question: trimmedQuestion,
        }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          data.detail || 'Unable to get a response from Airi.'
        )
      }

      setMessages((previous) => [
        ...previous,
        {
          role: 'assistant',
          content: data.answer,
        },
      ])
    } catch (error) {
      setChatError(error.message || 'Something went wrong.')
    } finally {
      setAsking(false)
    }
  }

  // --------------------------------------------------
  // Suggested question handler
  // --------------------------------------------------
  const handleSuggestedQuestion = (suggestedQuestion) => {
    setQuestion(suggestedQuestion)
  }

  // --------------------------------------------------
  // New chat handler
  // --------------------------------------------------
  const handleNewChat = () => {
    setMessages([])
    setQuestion('')
    setChatError('')
  }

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
            <p className="text-xs text-slate-400">
              Research Assistant
            </p>
          </div>
        </div>

        {/* New Chat */}
        <button
          onClick={handleNewChat}
          className="flex items-center justify-center gap-2 w-full rounded-xl bg-blue-600 hover:bg-blue-500 py-3 font-medium transition mb-8"
        >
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

        {/* Upload Section */}
        <div className="mt-10">
          <p className="text-xs uppercase tracking-widest text-slate-500 mb-4">
            Your Library
          </p>

          <button
            onClick={() => fileInputRef.current?.click()}
            disabled={uploading}
            className="flex items-center gap-3 w-full rounded-lg border border-dashed border-slate-600 px-3 py-4 text-sm text-slate-400 hover:border-blue-400 hover:text-white transition disabled:opacity-50"
          >
            <Upload size={18} />
            {uploading ? 'Uploading...' : 'Upload document'}
          </button>

          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf,.txt"
            className="hidden"
            onChange={handleFileUpload}
          />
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
            {messages.length === 0 && (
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
            )}

            {/* Chat Messages */}
            {messages.length > 0 && (
              <div className="space-y-6 mb-8">
                {messages.map((message, index) => (
                  <div
                    key={index}
                    className={`flex ${
                      message.role === 'user'
                        ? 'justify-end'
                        : 'justify-start'
                    }`}
                  >
                    <div
                      className={`max-w-[85%] rounded-2xl px-5 py-4 ${
                        message.role === 'user'
                          ? 'bg-blue-600 text-white'
                          : 'bg-white border border-slate-200 text-slate-700'
                      }`}
                    >
                      <p className="text-xs font-semibold mb-2 opacity-70">
                        {message.role === 'user' ? 'You' : 'Airi'}
                      </p>

                      <p className="text-sm leading-7 whitespace-pre-wrap">
                        {message.content}
                      </p>
                    </div>
                  </div>
                ))}

                {asking && (
                  <div className="flex justify-start">
                    <div className="bg-white border border-slate-200 rounded-2xl px-5 py-4 text-sm text-slate-500">
                      Airi is researching...
                    </div>
                  </div>
                )}
              </div>
            )}

            {/* Upload Status */}
            {uploadMessage && (
              <div
                className={`mb-6 rounded-xl border px-4 py-3 text-sm ${
                  uploadError
                    ? 'border-red-200 bg-red-50 text-red-700'
                    : 'border-blue-200 bg-blue-50 text-blue-700'
                }`}
              >
                {uploadMessage}
              </div>
            )}

            {/* Uploaded Documents */}
            {uploadedFiles.length > 0 && (
              <div className="mb-8 rounded-xl border border-slate-200 bg-white p-4">
                <h3 className="font-semibold text-sm mb-3">
                  Uploaded documents
                </h3>

                {uploadedFiles.map((file, index) => (
                  <div
                    key={`${file.filename}-${index}`}
                    className="flex items-center gap-3 py-2"
                  >
                    <FileText size={18} className="text-blue-600" />

                    <div>
                      <p className="text-sm font-medium">
                        {file.filename}
                      </p>

                      <p className="text-xs text-slate-400">
                        {file.pages_loaded} pages · {file.chunks_indexed} chunks indexed
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {/* Suggested Questions */}
            {messages.length === 0 && (
              <div className="grid sm:grid-cols-2 gap-4 mb-12">

                <button
                  onClick={() =>
                    handleSuggestedQuestion(
                      'Summarize the uploaded research paper.'
                    )
                  }
                  className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition"
                >
                  <FileText size={20} className="text-blue-600 mb-3" />

                  <h3 className="font-semibold text-sm">
                    Summarize a research paper
                  </h3>

                  <p className="text-xs text-slate-400 mt-2">
                    Understand the key findings and contributions.
                  </p>
                </button>

                <button
                  onClick={() =>
                    handleSuggestedQuestion(
                      'Explain the important technical concepts in the uploaded research paper.'
                    )
                  }
                  className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition"
                >
                  <Brain size={20} className="text-purple-600 mb-3" />

                  <h3 className="font-semibold text-sm">
                    Explain complex concepts
                  </h3>

                  <p className="text-xs text-slate-400 mt-2">
                    Break down difficult research ideas.
                  </p>
                </button>

                <button
                  onClick={() =>
                    handleSuggestedQuestion(
                      'What are the main research questions addressed in the uploaded paper?'
                    )
                  }
                  className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition"
                >
                  <MessageSquare size={20} className="text-emerald-600 mb-3" />

                  <h3 className="font-semibold text-sm">
                    Ask questions about a paper
                  </h3>

                  <p className="text-xs text-slate-400 mt-2">
                    Get answers grounded in your documents.
                  </p>
                </button>

                <button
                  onClick={() =>
                    handleSuggestedQuestion(
                      'Suggest possible future research directions based on the uploaded paper.'
                    )
                  }
                  className="text-left bg-white border border-slate-200 rounded-2xl p-5 hover:border-blue-300 hover:shadow-md transition"
                >
                  <Sparkles size={20} className="text-orange-500 mb-3" />

                  <h3 className="font-semibold text-sm">
                    Explore research directions
                  </h3>

                  <p className="text-xs text-slate-400 mt-2">
                    Discover ideas for your next project.
                  </p>
                </button>
              </div>
            )}
          </div>
        </section>

        {/* MESSAGE COMPOSER */}
        <footer className="bg-white border-t border-slate-200 px-6 py-5">
          <form onSubmit={handleAskQuestion} className="max-w-3xl mx-auto">

            {chatError && (
              <div className="mb-3 rounded-lg bg-red-50 border border-red-200 px-4 py-3 text-sm text-red-700">
                {chatError}
              </div>
            )}

            <div className="flex items-end gap-3 border border-slate-200 rounded-2xl bg-slate-50 p-3 focus-within:border-blue-400 transition">
              <textarea
                rows="1"
                value={question}
                onChange={(event) => setQuestion(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === 'Enter' && !event.shiftKey) {
                    event.preventDefault()
                    event.currentTarget.form.requestSubmit()
                  }
                }}
                placeholder="Ask Airi about your research..."
                maxLength={2000}
                disabled={asking}
                className="flex-1 resize-none bg-transparent outline-none text-sm py-2 text-slate-700 placeholder:text-slate-400 disabled:opacity-50"
              />

              <button
                type="submit"
                disabled={asking || question.trim().length < 3}
                className="p-3 rounded-xl bg-blue-600 text-white hover:bg-blue-500 transition disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {asking ? '...' : <Send size={18} />}
              </button>
            </div>

            <p className="text-center text-xs text-slate-400 mt-3">
              Press Enter to send · Shift + Enter for a new line
            </p>
          </form>
        </footer>
      </main>
    </div>
  )
}

export default Workspace
