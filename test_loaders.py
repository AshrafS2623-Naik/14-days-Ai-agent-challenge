from studybuddy.loaders import load_all, load_web_page

# Load local documents
documents = load_all("data")

print("\nLOCAL DOCUMENT RESULTS")
print("----------------------")

print("Total documents:", len(documents))

for index, doc in enumerate(documents, start=1):
    print(f"\nDocument {index}")
    print("Source:", doc.metadata.get("source"))
    print("Metadata:", doc.metadata)
    print("Content preview:", doc.page_content[:150])


# Load web page
url = "https://react-lm.github.io/"
web_documents = load_web_page(url)

print("\nWEB PAGE RESULTS")
print("----------------")

print("Total documents:", len(web_documents))

for doc in web_documents:
    print("Metadata:", doc.metadata)
    print("Content preview:", doc.page_content[:150])
