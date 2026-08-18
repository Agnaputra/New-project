import type { Metadata } from "next";
import { Barlow_Condensed, IBM_Plex_Mono, Manrope } from "next/font/google";
import "./globals.css";
import { Footer } from "@/components/Footer";
import { Navbar } from "@/components/Navbar";
import { VirtualBaristaWidget } from "@/components/VirtualBaristaWidget";
const display = Barlow_Condensed({ subsets: ["latin"], weight: ["500", "600", "700"], variable: "--font-display" });
const sans = Manrope({ subsets: ["latin"], variable: "--font-sans" });
const mono = IBM_Plex_Mono({ subsets: ["latin"], weight: ["400", "500", "600"], variable: "--font-mono" });
export const metadata: Metadata = { title: "52 Coffee & Roastery", description: "Artisanal roasting, precision extraction." };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="id"><body className={`${display.variable} ${sans.variable} ${mono.variable}`}><Navbar />{children}<Footer /><VirtualBaristaWidget /></body></html>; }
