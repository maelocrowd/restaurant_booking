import "./globals.css";
import type { ReactNode } from "react";

export const metadata = {
  title: "Restaurant Booking",
  description: "Responsive restaurant booking web app"
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-slate-50 text-slate-900">
        <header className="border-b bg-white">
          <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-3">
            <h1 className="text-xl font-semibold tracking-tight">Restaurant Booking</h1>
          </div>
        </header>
        <main className="mx-auto max-w-5xl px-4 py-6">{children}</main>
      </body>
    </html>
  );
}



