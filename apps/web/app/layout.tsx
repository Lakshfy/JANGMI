import type { Metadata, Viewport } from "next";
import "./globals.css";
import { SiteHeader } from "@/components/site-header";

export const metadata: Metadata = {
  title: {
    default: "JANGMI — Same movie. Same voices. Every language.",
    template: "%s | JANGMI",
  },
  description:
    "Discover a more connected way to experience stories across languages. Watch, explore Live Dub, and create with JANGMI.",
  applicationName: "JANGMI",
  metadataBase: new URL("https://example.com"),
  openGraph: {
    title: "JANGMI — Same movie. Same voices. Every language.",
    description: "Stories should sound like home, in every language.",
    type: "website",
  },
  robots: { index: false, follow: true },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#090b12",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <SiteHeader />
        <main>{children}</main>
        <footer className="site-footer">
          <a className="wordmark" href="/">JANGMI<span>®</span></a>
          <p>Same movie. Same voices. Every language.</p>
          <span>Early product build · Not a streaming service yet</span>
        </footer>
      </body>
    </html>
  );
}
