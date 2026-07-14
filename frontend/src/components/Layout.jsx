import { BriefcaseBusiness, CircleUserRound, CreditCard, FileText, Handshake, LayoutDashboard, LogOut, Menu, Search, ShieldCheck, Sparkles, X } from 'lucide-react'
import { useState } from 'react'
import { NavLink, Outlet } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Layout() {
  const { user, logout } = useAuth()
  const [open, setOpen] = useState(false)
  const links = [
    { to: '/dashboard', label: 'Overview', icon: LayoutDashboard },
    ...(user.role === 'va' ? [{ to: '/marketplace', label: 'Find Work', icon: Search }] : []),
    ...(user.role === 'client' ? [{ to: '/jobs', label: 'My Jobs', icon: BriefcaseBusiness }] : []),
    ...(user.role !== 'admin' ? [{ to: '/applications', label: 'Applications', icon: FileText }] : []),
    { to: '/contracts', label: 'Contracts', icon: Handshake },
    { to: '/payments', label: 'Payments', icon: CreditCard },
    ...(user.role !== 'admin' ? [{ to: '/profile', label: 'Profile', icon: CircleUserRound }] : []),
    ...(user.role === 'admin' ? [{ to: '/admin', label: 'Administration', icon: ShieldCheck }] : []),
  ]

  return (
    <div className="app-shell">
      <button className="mobile-menu" onClick={() => setOpen(!open)} aria-label="Toggle menu">{open ? <X /> : <Menu />}</button>
      <aside className={`sidebar ${open ? 'open' : ''}`}>
        <div className="brand"><span className="brand-mark"><Sparkles size={20} /></span><span>Virtuopia</span></div>
        <div className="user-summary">
          <div className="avatar">{user.full_name.charAt(0).toUpperCase()}</div>
          <div><strong>{user.full_name}</strong><span>{user.role === 'va' ? 'Virtual Assistant' : user.role === 'client' ? 'Business Client' : 'Platform Admin'}</span></div>
        </div>
        <nav>
          {links.map(({ to, label, icon: Icon }) => (
            <NavLink key={to} to={to} onClick={() => setOpen(false)} className={({ isActive }) => isActive ? 'active' : ''}>
              <Icon size={19} /><span>{label}</span>
            </NavLink>
          ))}
        </nav>
        <button className="logout-button" onClick={logout}><LogOut size={18} /> Sign out</button>
      </aside>
      <main className="content"><Outlet /></main>
      {open && <div className="sidebar-backdrop" onClick={() => setOpen(false)} />}
    </div>
  )
}
