from huggingface_hub import HfApi

# HfApi reads your token from the HF_TOKEN environment variable if it is set.
# Set it in your terminal session; do not paste the token into your file.
api = HfApi()

# recursive=False lists ONE level only, so the request is small and quick.
for entry in api.list_repo_tree("GSMA/3GPP", repo_type="dataset",
                                path_in_repo="marked/Rel-19/23_series/23434", recursive=False):
    print(entry.path, getattr(entry, "size", ""))