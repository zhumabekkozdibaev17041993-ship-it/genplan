import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Қоғамдық тыңдаулар | Общественные слушания",
  description: "Шахтинск қаласының бас жоспары бойынша тіркеу және дауыс беру",
  icons: {
    icon: "/favicon.svg",
    shortcut: "/favicon.svg",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="kk">
      <body>{children}</body>
    </html>
  );
}
