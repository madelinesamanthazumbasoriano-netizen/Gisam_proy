"""Capa LLM opcional de GISAM.

Carga el modelo local solo cuando existe y solo usa el contenido conversacional
como contexto. Si no hay modelo, devuelve None y el motor híbrido continúa con
su respuesta segura.
"""
from __future__ import annotations

from typing import Any

_tokenizer: Any = None
_modelo: Any = None
_intento_carga = False


def llm_disponible() -> bool:
    try:
        from pathlib import Path
        import config
        return config.GENERATIVE_MODEL_PATH.is_dir() and any(config.GENERATIVE_MODEL_PATH.iterdir())
    except Exception:
        return False


def _cargar():
    global _tokenizer, _modelo, _intento_carga
    if _intento_carga:
        return _tokenizer, _modelo
    _intento_carga = True

    if not llm_disponible():
        return None, None

    try:
        from models.mod_generativo import cargar_modelo_generativo
        _tokenizer, _modelo = cargar_modelo_generativo()
    except Exception:
        _tokenizer, _modelo = None, None

    return _tokenizer, _modelo


def generar_con_llm(
    *,
    texto: str,
    emocion: str,
    contexto: list[dict[str, str]],
) -> str | None:
    tokenizer, modelo = _cargar()
    if tokenizer is None or modelo is None:
        return None

    try:
        import torch
        from models.mod_generativo import construir_prompt

        prompt = construir_prompt(texto, emocion, contexto)
        entradas = tokenizer(prompt, return_tensors="pt")
        dispositivo = next(modelo.parameters()).device
        entradas = {k: v.to(dispositivo) for k, v in entradas.items()}

        with torch.inference_mode():
            salida = modelo.generate(
                **entradas,
                max_new_tokens=220,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                pad_token_id=tokenizer.eos_token_id,
            )

        texto_generado = tokenizer.decode(
            salida[0][entradas["input_ids"].shape[1]:],
            skip_special_tokens=True,
        ).strip()

        return texto_generado or None
    except Exception:
        return None
