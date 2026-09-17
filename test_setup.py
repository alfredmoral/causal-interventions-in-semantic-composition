import torch
import pyvene as pv
from transformers import AutoTokenizer, AutoModelForCausalLM

print("PyTorch:", torch.__version__)
print("MPS disponible:", torch.backends.mps.is_available())  # debe dar False en Intel, es correcto

model_name = "gpt2"
model = AutoModelForCausalLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

pv_model = pv.IntervenableModel({
    "layer": 0,
    "component": "mlp_output",
    "intervention": lambda b, s: b  # intervención identidad, solo para probar que carga
}, model=model)

print("pyvene cargó correctamente.")
