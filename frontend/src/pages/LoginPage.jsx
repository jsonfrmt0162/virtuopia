import { ArrowLeft, Sparkles } from 'lucide-react'
import { useState } from 'react'
import { Link, Navigate, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function LoginPage() {
  const { user, login } = useAuth(); const navigate = useNavigate()
  const [form, setForm] = useState({ email: '', password: '' }); const [error, setError] = useState(''); const [busy, setBusy] = useState(false)
  if (user) return <Navigate to="/dashboard" replace />
  const submit = async (e) => { e.preventDefault(); setBusy(true); setError(''); try { await login(form); navigate('/dashboard') } catch (err) { setError(err.message) } finally { setBusy(false) } }
  return <div className="auth-page"><div className="auth-panel"><Link className="back-link" to="/"><ArrowLeft size={17}/> Back to home</Link><div className="brand dark"><span className="brand-mark"><Sparkles size={20}/></span><span>Virtuopia</span></div><div className="auth-copy"><span className="eyebrow">Welcome back</span><h1>Continue building great work.</h1><p>Sign in to manage your opportunities, applications, contracts, and payments.</p></div><form onSubmit={submit} className="auth-form">{error && <div className="alert error">{error}</div>}<label>Email address<input type="email" required value={form.email} onChange={e=>setForm({...form,email:e.target.value})} placeholder="you@example.com"/></label><label>Password<input type="password" required value={form.password} onChange={e=>setForm({...form,password:e.target.value})} placeholder="••••••••"/></label><button className="button button-primary full" disabled={busy}>{busy ? 'Signing in…' : 'Sign in'}</button></form><p className="auth-switch">New to Virtuopia? <Link to="/register">Create an account</Link></p></div><div className="auth-art"><div><span>VIRTUOPIA</span><h2>Professional talent.<br/>Purposeful partnerships.</h2><p>A single place to meet, collaborate, and grow.</p></div></div></div>
}
