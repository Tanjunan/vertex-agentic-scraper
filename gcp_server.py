import sys
import time
import langchain_community.chat_models

# 1. Keep our stable monkey patch intact
try:
    from langchain_ollama import ChatOllama
    langchain_community.chat_models.ChatOllama = ChatOllama
    print("🔧 Successfully monkey-patched ChatOllama pathing.")
except ImportError:
    class FakeChatOllama: pass
    langchain_community.chat_models.ChatOllama = FakeChatOllama

# 2. Import the model architecture
from langchain_google_vertexai import ChatVertexAI
from scrapegraphai.graphs import SmartScraperGraph

# !!! UPDATE THIS STRING WITH YOUR NEW LAB PROJECT ID !!!
project_id = "qwiklabs-gcp-04-79bb1e46670c"
location = "us-east1" 

print(" Initializing Vertex AI Gemini instance...")
gcp_llm = ChatVertexAI(
    model_name="gemini-2.5-flash",
    project=project_id,
    location=location
)

# 3. Add the explicitly required model metadata fields and anti-bot bypasses
# 3. Add the explicitly required model metadata fields and properly nested loader configs
# 3. Use standard, fully-supported configuration keys
graph_config = {
    "llm": {
        "model_instance": gcp_llm,
        "model_tokens": 1048576,
    },
    "verbose": True,
    "headless": True, # Runs the browser execution silently inside Cloud Shell
    "timeout": 200    # Gives heavy real estate pages up to 2 minutes to load
}

# Website url to test
#target_url = "https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/latest-release"
#target_url = "https://en.wikipedia.org/wiki/States_and_territories_of_Australia"
#target_url = "https://finance.yahoo.com/markets/world-regions/asia-pacific/"
target_url = "https://www.macrobusiness.com.au/category/australian-property/"

scraper = SmartScraperGraph(
    #prompt="Extract the latest Consumer Price Index (CPI) figures. Capture the percentage change for the quarter, the annual inflation rate, and a structured array of the main contributing groups (e.g., housing, food, transport) along with their respective percentage movements.",
    #prompt="Extract a structured list of all Australian states and territories from the main table. For each state or territory, capture its name, its abbreviation, its capital city, and its population or area size.",
    #prompt="Extract a list of the main market indexes displayed on the page. For each index, capture the index name (e.g., S&P/ASX 200 or Nikkei 225), the current trading price value, and the percentage change change.",
    "Extract a list of the latest property articles from the feed. For each article, capture the title headline, the publication date or author name, and the URL link to the full article if visible.",
    source=target_url,
    config=graph_config
)

print(" Launching local headless browser engine via GCP...")
result = scraper.run()
print("\n Extraction Complete! Structured JSON output:")
print(result)

# Checkpoint 1: Start the clock right before launching the graph
start_time = time.time()

print(" Execution started. Initializing browser nodes...")
result = scraper.run()

# Checkpoint 2: Stop the clock the millisecond the result payload returns
end_time = time.time()

# 4. Calculate performance metrics
total_execution_time = end_time - start_time

print("--------------------------------------------")
print(f" PERFORMANCE REPORT:")
print(f"   • Target URL: {target_url}")
print(f"   • Total Pipeline Duration: {total_execution_time:.2f} seconds")
print("--------------------------------------------\n")

print(" Extraction Complete! Structured JSON output:")
print(result)