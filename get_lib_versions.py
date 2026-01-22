import importlib.metadata
packages = [
    "ragas==0.3.4",
    "langchain-mcp-adapters==0.1.10",
    "mcp==1.14.0",
    "ddgs==9.6.0",
    "langchain-openai==0.3.32",
]
for pkg in packages:
    try:
        version = importlib.metadata.version(pkg)
        print(f"{pkg}=={version}")
    except importlib.metadata.PackageNotFoundError:
        print(f"{pkg} (not installed)")