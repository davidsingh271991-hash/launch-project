from huggingface_hub import hf_hub_download

path = hf_hub_download(
    repo_id="FronkonGames/steam-games-dataset",
    repo_type="dataset",
    filename="games.csv",
    local_dir="data/raw",
)
print("Saved to", path)