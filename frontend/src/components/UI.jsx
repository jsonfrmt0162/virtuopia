import { BriefcaseBusiness, Building2, CircleDollarSign, FileText, Handshake, Users } from 'lucide-react'

const iconMap = { users: Users, building: Building2, briefcase: BriefcaseBusiness, wallet: CircleDollarSign, file: FileText, handshake: Handshake }

export function PageHeader({ eyebrow, title, description, action }) {
  return <div className="page-header"><div><span className="eyebrow">{eyebrow}</span><h1>{title}</h1><p>{description}</p></div>{action}</div>
}

export function StatCard({ item }) {
  const Icon = iconMap[item.icon] || BriefcaseBusiness
  return <div className="stat-card"><div className="stat-icon"><Icon size={22} /></div><div><span>{item.label}</span><strong>{item.money ? money(item.value) : item.value}</strong></div></div>
}

export function StatusBadge({ status }) {
  return <span className={`status status-${status}`}>{status}</span>
}

export function EmptyState({ title, description }) {
  return <div className="empty-state"><div className="empty-icon">✦</div><h3>{title}</h3><p>{description}</p></div>
}

export function money(value) {
  return new Intl.NumberFormat('en-PH', { style: 'currency', currency: 'PHP', maximumFractionDigits: 2 }).format(Number(value || 0))
}

export function formatDate(value) {
  if (!value) return '—'
  return new Intl.DateTimeFormat('en-PH', { dateStyle: 'medium' }).format(new Date(value))
}
