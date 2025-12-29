from huggingface_hub import hf_hub_download
from llama_cpp import Llama

# modèle  depuis Hugging Face
model_name_or_path = "JeffreyYAJ/mini-llama-test"
model_file = "llama-3.2-1b-instruct.Q8_0.gguf"

print(f"Téléchargement du modèle {model_name_or_path}...")
model_path = hf_hub_download(repo_id=model_name_or_path, filename=model_file)


print("Chargement du modèle en mémoire...")
llm = Llama(
    model_path=model_path,
    n_ctx=2048, 
    n_threads=6 
)

prompt = "Instruction: Explique moi ce qu'est un atome.\nRéponse:"

output = llm(
    prompt,
    max_tokens=200, # Longueur de la réponse
    stop=["Instruction:", "\n\n"], # Pour éviter qu'il ne parle tout seul
    echo=True
)

print("-" * 30)
print(output['choices'][0]['text'])
