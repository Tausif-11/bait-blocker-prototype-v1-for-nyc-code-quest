# 🚫 BaitBlocker

> **Track NYC-03:** Build Something That Makes the Internet Less Annoying  
> **Submission Phase:** Round 1 (Ideation & Functional Prototype)  
> **Team:** ThreadOne (Solo Developer)  
> **Developer:** Tausif-11

---

## 💡 Project Vision

The modern web browsing experience has become intensely frustrating. When clicking an informational link, the core content is often buried under a barrage of cookie banners, email newsletters, auto-playing videos, and heavy advertising scripts. This digital clutter destroys text readability, slows down device performance, and compromises user privacy via background trackers.

**BaitBlocker** solves this problem at the network layer. It intercepts a cluttered web page's raw data, programmatically isolates and strips out non-essential elements, and delivers a pristine, unified reading layout to the user in milliseconds.

---

## 🎯 Target Audience & Project Scope

* **Primary Use Case:** BaitBlocker is built specifically for users who want to read cluttered informational pages, blog posts, documentation, and digital journalism formats on **traditional news websites** smoothly and without distraction.
* **Prototype Disclaimer:** This software is currently a **functional prototype** designed to showcase core Document Object Model (DOM) data-cleansing pipelines. It is optimized for standard semantic HTML structures. It is **not** currently engineered to scrape or parse highly dynamic, heavily interactive, or strictly protected platforms (such as Quora, Medium paywalls, or deeply nested single-page JavaScript frameworks).

---

## ✨ Core Features

* **Zero-Script Text Ingestion:** Fetches HTML data asynchronously, neutralizing tracker scripts and modal pop-ups before they execute locally.
* **Ultra-Fast DOM Cleansing:** Utilizes a C-optimized parsing tree engine (`Selectolax`) to programmatically drop junk tags (`<script>`, `<style>`, `<nav>`, `<aside>`, `<iframe>`, etc.).
* **Readability Analytics:** Instantly displays automated reading diagnostics, including an accurate word count and estimated time to read.
* **Responsive Markdown Render:** Delivers a beautifully structured, native reading canvas using Streamlit.

---

## 🛠️ Tech Stack & Architecture

* **Frontend Dashboard:** `Streamlit` (Clean, pythonic UI layer)
* **Asynchronous Networking:** `httpx` + `asyncio` (Concurrent, non-blocking requests)
* **High-Speed HTML Parsing:** `Selectolax` (Ultra-fast, low-overhead DOM tree slicing)

### Data Workflow Pipeline:
[ User Cluttered URL Input ]  (Streamlit Frontend Dashboard)
│
▼
[ Async Request Engine ]     (Python httpx Client + Browser Spoofing)
│
▼
[ DOM Extraction Layer ]     (Selectolax HTML Parser Engine)
│
├──> [ Decomposes: script, style, nav, footer, header, aside ]
└──> [ Filters & Extracts: h1 titles + p text fragments > 30 chars ]
│
▼
[ Unified Reader Canvas ]    (Clean Markdown Streamlit Output View)



