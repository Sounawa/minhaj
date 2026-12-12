#!/usr/bin/env python3
"""Assistant de lecture VLM — z-ai vision, sortie JSON propre.
Usage: python3 vlm.py <image> <prompt> [--thinking]
Imprime le contenu texte uniquement."""
import sys, subprocess, json, os, tempfile

def vlm(image: str, prompt: str, thinking: bool = False) -> str:
    cmd = ["z-ai", "vision", "-p", prompt, "-i", image]
    if thinking:
        cmd.append("-t")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)
    txt = r.stdout + "\n" + r.stderr
    i = txt.find("{")
    if i < 0:
        raise RuntimeError("pas de JSON dans la sortie: " + txt[:300])
    return json.loads(txt[i:])["choices"][0]["message"]["content"]

if __name__ == "__main__":
    img = sys.argv[1]
    prompt = sys.argv[2]
    th = "--thinking" in sys.argv
    print(vlm(img, prompt, th))
