
import time

from studybuddy.loaders import load_all, load_web_page
from studybuddy.chains import summarise_documents


# Load the web page
web_docs = load_web_page("https://react-lm.github.io/")

# Load the PDF pages
local_docs = load_all("data")

pdf_docs = [
    doc for doc in local_docs
    if doc.metadata.get("source", "").lower().endswith(".pdf")
]


# Test Stuff
print("\n========== STUFF SUMMARISATION ==========")

start = time.perf_counter()

web_summary = summarise_documents(
    web_docs,
    method="stuff"
)

stuff_time = time.perf_counter() - start

print(web_summary)
print(f"\nStuff time: {stuff_time:.2f} seconds")


# Test Map-Reduce
print("\n========== MAP-REDUCE SUMMARISATION ==========")

start = time.perf_counter()

pdf_summary = summarise_documents(
    pdf_docs,
    method="map_reduce"
)

map_reduce_time = time.perf_counter() - start

print(pdf_summary)
print(f"\nMap-reduce time: {map_reduce_time:.2f} seconds")


# Comparison
print("\n========== COMPARISON ==========")

print(f"Stuff:      {stuff_time:.2f} seconds")
print(f"Map-reduce: {map_reduce_time:.2f} seconds")
print(f"PDF pages:  {len(pdf_docs)}")
print(f"Web docs:   {len(web_docs)}")
