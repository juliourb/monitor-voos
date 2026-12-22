# CÉLULA 1 — INSTALAÇÃO
# Instala só o que estiver faltando (no GitHub Actions o requirements.txt já resolve).
# A fli vem do GitHub (v0.11.1, novembro/2026), porque a versão do PyPI ainda usa
# um endpoint de calendário que o Google bloqueou em agosto/2026.
import importlib.util, subprocess, sys

def _instalar(pacote_import, spec_pip):
    if importlib.util.find_spec(pacote_import) is None:
        print(f"Instalando {spec_pip} ...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", spec_pip], check=False)

_instalar("fli", "flights @ git+https://github.com/punitarani/fli.git@f43a92d85fcab34d80ea822c6cb0870aaeb33d90")
_instalar("fast_flights", "fast-flights")
_instalar("pyarrow", "pyarrow")
print("Dependências OK.")
