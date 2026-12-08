import { Link, Outlet } from "react-router-dom";

export default function AppLayout() {
  return (
    <div className="min-h-screen">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-5xl items-center justify-between px-6 py-4">
          <Link to="/" className="font-display text-xl font-semibold tracking-tight text-ink">
            ProcureResolve
          </Link>
          <nav className="flex gap-4 text-sm text-slate-600">
            <Link className="hover:text-accent" to="/">
              Home
            </Link>
            <Link className="hover:text-accent" to="/health">
              System health
            </Link>
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-5xl px-6 py-10">
        <Outlet />
      </main>
    </div>
  );
}
