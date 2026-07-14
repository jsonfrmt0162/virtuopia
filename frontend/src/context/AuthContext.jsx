import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { api } from '../api/client'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    const raw = localStorage.getItem('virtuopia_user')
    return raw ? JSON.parse(raw) : null
  })
  const [loading, setLoading] = useState(Boolean(localStorage.getItem('virtuopia_token')))

  useEffect(() => {
    if (!localStorage.getItem('virtuopia_token')) {
      setLoading(false)
      return
    }
    api('/auth/me')
      .then((me) => {
        setUser(me)
        localStorage.setItem('virtuopia_user', JSON.stringify(me))
      })
      .catch(() => logout())
      .finally(() => setLoading(false))
  }, [])

  const persistSession = (data) => {
    localStorage.setItem('virtuopia_token', data.access_token)
    localStorage.setItem('virtuopia_user', JSON.stringify(data.user))
    setUser(data.user)
  }

  const login = async (credentials) => {
    const data = await api('/auth/login', { method: 'POST', body: JSON.stringify(credentials) })
    persistSession(data)
    return data.user
  }

  const register = async (payload) => {
    const data = await api('/auth/register', { method: 'POST', body: JSON.stringify(payload) })
    persistSession(data)
    return data.user
  }

  const logout = () => {
    localStorage.removeItem('virtuopia_token')
    localStorage.removeItem('virtuopia_user')
    setUser(null)
  }

  const value = useMemo(() => ({ user, loading, login, register, logout }), [user, loading])
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => useContext(AuthContext)
