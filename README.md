
 # Mini-Llama Finetune

Ce projet démontre comment entraîner (fine-tune) un modèle de langage (LLM) sur le cloud et le déployer localement sur un CPU standard.

## Objectif
Prouver la faisabilité d'un cycle MLOps complet :
1. **Entraînement** : Fine-tuning de `Llama-3.2-1B` sur Google Colab (GPU T4) via Unsloth.
2. **Optimisation** : Conversion du modèle au format GGUF (Quantization Q8_0).
3. **Déploiement** : Exécution locale sur CPU via `llama-cpp-python`.

## Installation

```bash
git clone [https://github.com/JeffreyYAJ/Mini-Llama-Project.git](https://github.com/JeffreyYAJ/Mini-Llama-Project.git)
cd Mini-Llama-Project
pip install -r requirements.txt
```

## Utilisation
Lancez simplement le script. Il téléchargera automatiquement le modèle depuis mon Hugging Face lors de la première exécution.

```bash

python app.py
```

## Liens
Modèle entraîné (Hugging Face) : [https://huggingface.co/JeffreyYAJ/mini-llama-test]

Dataset utilisé : Alpaca Cleaned


