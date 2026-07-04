"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { LayoutDashboard, FileText, Briefcase, User, LogOut, Settings } from "lucide-react";

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const router = useRouter();
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      router.push("/login");
    } else {
      setLoading(false);
    }
  }, [router]);

  if (loading) return null;

  return (
    <div className="flex min-h-screen bg-zinc-950 text-zinc-100">
      {/* Sidebar */}
      <aside className="w-64 border-r border-zinc-800 bg-zinc-900/50 p-6">
        <div className="mb-10 flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-blue-600 font-bold text-white">
            AI
          </div>
          <span className="text-xl font-bold tracking-tight">Career Copilot</span>
        </div>

        <nav className="space-y-2">
          <Link href="/dashboard" className="flex items-center gap-3 rounded-lg bg-zinc-800/50 px-4 py-3 text-sm font-medium text-white transition hover:bg-zinc-800">
            <LayoutDashboard className="h-5 w-5 text-blue-500" />
            Dashboard
          </Link>
          <Link href="/dashboard/resumes" className="flex items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-zinc-400 transition hover:bg-zinc-800 hover:text-white">
            <FileText className="h-5 w-5" />
            Resumes
          </Link>
          <Link href="/dashboard/jobs" className="flex items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-zinc-400 transition hover:bg-zinc-800 hover:text-white">
            <Briefcase className="h-5 w-5" />
            Job Analysis
          </Link>
          <Link href="/dashboard/profile" className="flex items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-zinc-400 transition hover:bg-zinc-800 hover:text-white">
            <User className="h-5 w-5" />
            Profile
          </Link>
          <Link href="/dashboard/settings" className="flex items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-zinc-400 transition hover:bg-zinc-800 hover:text-white">
            <Settings className="h-5 w-5" />
            Settings
          </Link>
        </nav>

        <div className="absolute bottom-6 w-[calc(16rem-3rem)]">
          <button 
            onClick={() => {
              localStorage.removeItem("token");
              router.push("/login");
            }}
            className="flex w-full items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-red-400 transition hover:bg-red-500/10"
          >
            <LogOut className="h-5 w-5" />
            Logout
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 p-8">
        {children}
      </main>
    </div>
  );
}
