# Emulador de Digitação

App desktop (Python + Tkinter + `pynput`) que simula digitação automática de código de barras após uma contagem regressiva. Útil para testar sistemas que leem código via teclado (POS, WMS, etc).

## Rodar local (macOS / Linux / Windows)

```bash
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python barcode_simulator_view.py
```

## Build

### macOS `.app` (local)

```bash
pyinstaller EmuladorDigitacao.spec --clean --noconfirm
# resultado: dist/EmuladorDigitacao.app
```

### Windows `.exe` (via GitHub Actions)

PyInstaller **não faz cross-compile**, então o `.exe` é gerado num runner Windows no GitHub Actions.

**Setup inicial (uma vez):**

1. Criar repo vazio em [github.com/new](https://github.com/new) (privado serve — Actions tem 2.000 min/mês grátis em repos privados).
2. Conectar e enviar:
   ```bash
   git remote add origin git@github.com:<usuario>/<repo>.git
   git push -u origin main
   ```

**Gerar um `.exe`:**

- **Manual:** GitHub → aba **Actions** → workflow **Build Windows .exe** → **Run workflow** → aguardar ~3–5min → baixar o artifact `EmuladorDigitacao-exe`.
- **Release oficial:**
  ```bash
  git tag v1.0.0
  git push --tags
  ```
  O workflow cria uma Release com o `.exe` anexado.

O workflow está em [.github/workflows/build-windows.yml](.github/workflows/build-windows.yml).

## Arquivos principais

| Arquivo | Propósito |
|---|---|
| `barcode_simulator_view.py` | App GUI (Tkinter) — entry point |
| `barcode_simulator.py` | Versão CLI standalone |
| `EmuladorDigitacao.spec` | Spec PyInstaller (macOS `.app` + Windows `.exe`) |
| `requirements.txt` | `pynput`, `pyinstaller` |
