import sys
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

# 3. Add the explicitly required model metadata fields
graph_config = {
    "llm": {
        "model_instance": gcp_llm,
        "model_tokens": 1048576,
    },
    "verbose": True,
    "headless": True, 
}

# Setting up the sandbox test target
scraper = SmartScraperGraph(
    prompt="Extract a list of all quotes. For each quote, capture the text, the author name, and an array of associated tags.",
    source="https://quotes.toscrape.com/",
    config=graph_config
)

print(" Launching local headless browser engine via GCP...")
result = scraper.run()
print("\n Extraction Complete! Structured JSON output:")
print(result)