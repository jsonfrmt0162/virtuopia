import { ArrowRight, BadgeCheck, BriefcaseBusiness, CheckCircle2, CreditCard, Globe2, Sparkles, UsersRound } from 'lucide-react'
import { Link } from 'react-router-dom'

export default function HomePage() {
  return <div className="landing">
    <header className="landing-nav">
      <div className="brand dark"><span className="brand-mark"><Sparkles size={20} /></span><span>Virtuopia</span></div>
      <nav><a href="#how">How it works</a><a href="#features">Features</a><Link to="/login">Sign in</Link><Link className="button button-primary small" to="/register">Get started</Link></nav>
    </header>
    <main>
      <section className="hero">
        <div className="hero-copy">
          <span className="hero-badge"><Globe2 size={16} /> Work without borders</span>
          <h1>Where exceptional <em>talent</em> meets ambitious business.</h1>
          <p>Virtuopia gives virtual assistants a credible professional home and helps growing companies discover, hire, and pay the right people.</p>
          <div className="hero-actions"><Link className="button button-primary" to="/register">Join Virtuopia <ArrowRight size={18} /></Link><a className="button button-ghost" href="#how">See how it works</a></div>
          <div className="trust-row"><span><CheckCircle2 size={17}/> Verified profiles</span><span><CheckCircle2 size={17}/> Clear contracts</span><span><CheckCircle2 size={17}/> Managed payouts</span></div>
        </div>
        <div className="hero-visual">
          <div className="glow-card main-talent-card"><div className="mini-profile"><div className="photo">AM</div><div><strong>Alex Morgan</strong><span>Executive Virtual Assistant</span></div><BadgeCheck size={20}/></div><div className="skills"><span>Calendar Management</span><span>Customer Support</span><span>Research</span></div><div className="talent-footer"><strong>₱520/hr</strong><span>Available now</span></div></div>
          <div className="floating-card jobs-float"><BriefcaseBusiness/><div><strong>128</strong><span>Open opportunities</span></div></div>
          <div className="floating-card payout-float"><CreditCard/><div><strong>Payment released</strong><span>Contract #VRT-1042</span></div></div>
          <div className="orb orb-one"/><div className="orb orb-two"/>
        </div>
      </section>
      <section className="metrics"><div><strong>Global</strong><span>talent network</span></div><div><strong>One</strong><span>trusted workspace</span></div><div><strong>Clear</strong><span>fees and payouts</span></div><div><strong>Role-based</strong><span>client and VA tools</span></div></section>
      <section id="how" className="section"><div className="section-heading"><span className="eyebrow">A better hiring journey</span><h2>From introduction to impact.</h2><p>Everything both sides need to build a strong, transparent working relationship.</p></div><div className="steps-grid">
        {[['01','Create a profile','VAs showcase skills and rates. Clients present their business and hiring needs.'],['02','Find the right match','Publish opportunities, search the marketplace, and review thoughtful applications.'],['03','Work with confidence','Turn accepted applications into contracts with agreed rates and schedules.'],['04','Manage every payout','Record client funding, platform fees, and VA releases in one clear ledger.']].map(([n,t,d])=><div className="step-card" key={n}><span>{n}</span><h3>{t}</h3><p>{d}</p></div>)}
      </div></section>
      <section id="features" className="feature-band"><div><span className="eyebrow light">Built for both sides</span><h2>A professional marketplace—not just another job board.</h2><p>Virtuopia organizes hiring, agreements, and money movement so people can focus on excellent work.</p><Link className="button button-light" to="/register">Create your account <ArrowRight size={18}/></Link></div><div className="feature-list"><article><UsersRound/><div><h3>Talent profiles</h3><p>Rates, skills, experience, availability, and portfolio links.</p></div></article><article><BriefcaseBusiness/><div><h3>Business hiring</h3><p>Job publishing, applicant review, acceptance, and contracts.</p></div></article><article><CreditCard/><div><h3>Platform-managed payments</h3><p>Gross funding, owner fee, VA net payout, and release status.</p></div></article></div></section>
    </main>
    <footer><div className="brand dark"><span className="brand-mark"><Sparkles size={18}/></span><span>Virtuopia</span></div><p>Building opportunity without borders.</p><span>© {new Date().getFullYear()} Virtuopia</span></footer>
  </div>
}
