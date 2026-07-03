# 🛠️ Implementation Specification Document

> **Project System:** BaitBlocker (Track NYC-03 Prototype)  
> **Architecture Level:** Single-Node Asynchronous Document Processing Pipeline  
> **Evaluation Package:** Technical Implementation & Functionality Verification  

---

## 1. Technical Architecture & Engineering Choices

BaitBlocker is engineered to bypass heavy browser abstraction layers (like Selenium, Playwright, or Puppeteer) to maximize runtime efficiency and minimize memory footprints. The system performs document cleansing directly at the network and tree-node layer.

### Core Architecture Flow:
[ User Input URL ] ──> [ Async HTTPX Session ] ──> [ Raw Document Stream ]
│
▼
[ Streamlit UI Canvas ] <── [ Structural Metrics ] <── [ Selectolax Parser Tree ]
│
└── (Decomposes Clutter)


### Component Breakdown:
* **Network Intercept Engine (`httpx` + `asyncio`):** Utilizes non-blocking asynchronous HTTP requests. This architecture prevents thread-blocking during I/O operations, ensuring the user interface remains responsive while external data is pulled.
* **Document Object Model (DOM) Cleansing Layer (`selectolax`):** Chosen over standard parsing libraries because it wraps the C-optimized `Modest` parsing engine. It tokenizes and queries the HTML tree at raw native execution speeds, enabling milliseconds-level cleanup.
* **Interface Rendering Layer (`streamlit`):** Serves as a reactive dashboard framework that structures extracted data straight to a native Markdown visualization stream.

---

## 2. Defensive Engineering & Anti-Scraping Resilience

To ensure high functional performance across standard domains, the pipeline incorporates strategic network configurations:

1. **User-Agent & Fingerprint Spoofing:** Standard script requests are heavily blocked by server gates throwing `403 Forbidden` errors. The network client manually structures custom headers to simulate a valid modern Chromium browser environment (`Chrome/120.0.0.0`).
2. **Structural Content Validation:** Web text extraction often pulls useless layout fragments (nav links, button labels). The logic passes text blocks through a minimum character threshold constraint (`len(text) > 30`), filtering out structural noise.
3. **Graceful Exception Wrapping:** Rather than allowing unpacking failures or transport errors to crash the Streamlit server instance, the parsing engine traps runtime anomalies (`ValueError`, `ConnectTimeout`, `HTTPStatusError`) through a try-except structure, gracefully passing clean diagnostic codes down to the UI panel.

---

## 3. Strict Verification & Setup Instructions for Testers

Follow these exact steps to instantiate the local environment and verify the engine functionalities.

### Prerequisites:
Ensure you have a modern Python 3.10+ runtime workspace active on a Windows/Linux terminal interface.

### Step 1: Initialize Workspace and Dependencies
Open your terminal window inside the target repository path and execute the script installation command:
```powershell
cd "C:\ALPHA WORK SPACE\NYC Code Quest\Bait-Blocker-NYC-03"
python -m pip install httpx selectolax streamlit lxml beautifulsoup4
Step 2: Boot the Local Server Instance
Run the application execution script directly via the Python module flag:

PowerShell
python -m streamlit run bait_blocker.py
The terminal will initialize the thread pool and output local address endpoints (Default: http://localhost:8501).

Step 3: Run Evaluation Tests (Tester Protocol)
Copy a URL from a standard, layout-heavy digital journalism outlet or blog site (e.g., a news or tech site with extensive sidebars and ad blocks).

Paste the target URL inside the core text entry input block.

Select the "Cleanse Page ⚡" action button trigger.

Expected Behavior Verification: The script should execute in under 2 seconds, displaying clear reading analytics (Word Count and Estimated Read Time) and dropping the main article text cleanly onto the screen with zero advertisements, menus, or modal windows.

4. Architectural Boundaries (Prototype Limitations)
JavaScript Framework Boundaries: The core prototype targets semantic markup structures. Sites that render body content exclusively client-side via heavy Single Page Application frameworks (e.g., React, Vue, dynamic Quora endpoints) will surface fallback notifications indicating content is locked behind client-side framework layouts.

Paywall Authentication: Pages requiring user cookie sessions, token handshakes, or server-side paywall validation are skipped to respect target platform security layers.

---------------------------------------------------------------------------------------------------------------------