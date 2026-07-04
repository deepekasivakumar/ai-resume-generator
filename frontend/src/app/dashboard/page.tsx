"use client";

import { motion } from "framer-motion";
import { Upload, FileText, CheckCircle, TrendingUp } from "lucide-react";

export default function DashboardPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-white">Overview</h1>
        <p className="text-zinc-400">Welcome back! Here's your career progress.</p>
      </div>

      {/* Stat Cards */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        <motion.div
          whileHover={{ y: -5 }}
          className="rounded-xl border border-zinc-800 bg-zinc-900/50 p-6 shadow-sm backdrop-blur-sm"
        >
          <div className="mb-4 flex items-center gap-4">
            <div className="rounded-lg bg-blue-500/10 p-3 text-blue-500">
              <FileText className="h-6 w-6" />
            </div>
            <div>
              <p className="text-sm font-medium text-zinc-400">Average ATS Score</p>
              <h2 className="text-2xl font-bold text-white">78%</h2>
            </div>
          </div>
          <div className="h-2 w-full rounded-full bg-zinc-800">
            <div className="h-2 w-[78%] rounded-full bg-blue-500"></div>
          </div>
        </motion.div>

        <motion.div
          whileHover={{ y: -5 }}
          className="rounded-xl border border-zinc-800 bg-zinc-900/50 p-6 shadow-sm backdrop-blur-sm"
        >
          <div className="mb-4 flex items-center gap-4">
            <div className="rounded-lg bg-green-500/10 p-3 text-green-500">
              <CheckCircle className="h-6 w-6" />
            </div>
            <div>
              <p className="text-sm font-medium text-zinc-400">Interviews Prep</p>
              <h2 className="text-2xl font-bold text-white">4 Completed</h2>
            </div>
          </div>
        </motion.div>

        <motion.div
          whileHover={{ y: -5 }}
          className="rounded-xl border border-zinc-800 bg-zinc-900/50 p-6 shadow-sm backdrop-blur-sm"
        >
          <div className="mb-4 flex items-center gap-4">
            <div className="rounded-lg bg-purple-500/10 p-3 text-purple-500">
              <TrendingUp className="h-6 w-6" />
            </div>
            <div>
              <p className="text-sm font-medium text-zinc-400">Skill Match</p>
              <h2 className="text-2xl font-bold text-white">85%</h2>
            </div>
          </div>
          <div className="h-2 w-full rounded-full bg-zinc-800">
            <div className="h-2 w-[85%] rounded-full bg-purple-500"></div>
          </div>
        </motion.div>
      </div>

      {/* Actions */}
      <div className="grid gap-6 md:grid-cols-2">
        <div className="rounded-xl border border-zinc-800 bg-zinc-900/50 p-8 text-center transition hover:border-zinc-700">
          <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-full bg-blue-500/10 text-blue-500">
            <Upload className="h-8 w-8" />
          </div>
          <h3 className="mb-2 text-xl font-semibold text-white">New Career Analysis</h3>
          <p className="mb-6 text-sm text-zinc-400">
            Upload a resume and a job description to get ATS scoring, skill gap analysis, and tailored interview prep.
          </p>
          <button className="rounded-lg bg-blue-600 px-6 py-2.5 font-medium text-white transition hover:bg-blue-700">
            Start Analysis
          </button>
        </div>

        <div className="rounded-xl border border-zinc-800 bg-zinc-900/50 p-8">
          <h3 className="mb-4 text-xl font-semibold text-white">Recent Analyses</h3>
          <div className="space-y-4">
            {/* Placeholder for recent analyses */}
            {[1, 2, 3].map((i) => (
              <div key={i} className="flex items-center justify-between rounded-lg border border-zinc-800 bg-zinc-800/30 p-4">
                <div className="flex items-center gap-3">
                  <FileText className="h-5 w-5 text-zinc-400" />
                  <div>
                    <p className="text-sm font-medium text-zinc-200">Senior Frontend Engineer</p>
                    <p className="text-xs text-zinc-500">2 days ago</p>
                  </div>
                </div>
                <div className="text-right">
                  <p className="text-sm font-bold text-green-400">82% Match</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
