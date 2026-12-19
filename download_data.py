from huggingface_hub import snapshot_download

path = snapshot_download(
    "GSMA/3GPP",
    repo_type="dataset",
    allow_patterns="marked/Rel-19/23_series/23434/raw.md",
)
print(path)
