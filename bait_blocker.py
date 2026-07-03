import asyncio
import httpx
from selectolax.parser import HTMLParser
import streamlit as st

async def clean_webpage(url: str):
    # Spoofing standard browser headers so platforms like Quora don't block you instantly
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5"
    }
    
    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            response = await client.get(url, headers=headers)
            if response.status_code != 200:
                return "Error", f"Failed to fetch page. Status code: {response.status_code}", 0
    except Exception as e:
        return "Error", f"Network connection failed: {str(e)}", 0
            
    # Switch to Selectolax for ultra-fast C-optimized node tree scraping
    tree = HTMLParser(response.text)
    
    # Ripping out the junk elements cleanly
    for tag in ["script", "style", "nav", "footer", "iframe", "header", "aside", "noscript"]:
        for element in tree.css(tag):
            element.decompose()
        
    # Get Title
    title_element = tree.css_first("h1")
    title_text = title_element.text().strip() if title_element else "Cleaned Article View"
    
    # Grab readable paragraphs
    paragraphs = []
    for p in tree.css("p"):
        p_text = p.text().strip()
        if len(p_text) > 30: 
            paragraphs.append(p_text)
            
    if not paragraphs:
        cleaned_text = "Could not parse main article content. The webpage structure might be heavily hidden behind client-side Javascript frameworks."
    else:
        cleaned_text = "\n\n".join(paragraphs)
 
    word_count = len(cleaned_text.split())
    read_time = max(1, round(word_count / 200))
    
    return title_text, cleaned_text, read_time


st.set_page_config(page_title="BaitBlocker", page_icon="🚫", layout="wide")

st.title(" BaitBlocker")
st.subheader("Let's cut the noise & make internet readable again.")

# User URL Input Field
target_url = st.text_input("Paste the messy article URL here:", placeholder="https://example.com/annoying-article")

if st.button("Cleanse Page 🧹"):
    if target_url:
        with st.spinner("Executing server-side node extraction..."):
            # Run the asynchronous processing pipeline
            title, text, reading_time = asyncio.run(clean_webpage(target_url))
            
            if "Error" in title:
                st.error(title)
            else:
                st.success("Page Cleaned Successfully!")
                
                # Metrics Display Layout
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(label="Estimated Reading Time 🕰️", value=f"{reading_time} min")
                with col2:
                    st.metric(label="Word Count", value=f"{len(text.split())} words")
                    
                st.markdown("---")
                st.header(title)
                st.write(text)
    else:
        st.warning("Please enter a valid URL first.")
