# FDE — Frigorífico Mendoza

Motor de clasificación e extracción de pedidos por WhatsApp para un frigorífico. Toma mensajes en lenguaje natural, los envía a Claude (Anthropic) y devuelve un JSON validado con categoría, ítems, confianza y si requiere revisión humana.

## Requisitos

- Python **3.13+**
- Una API key de [Anthropic](https://console.anthropic.com/)
- [uv](https://docs.astral.sh/uv/) (recomendado) o `pip`

## Instalación

```bash
git clone https://github.com/facuperezbri/fde-frigorifico-mendoza.git
cd fde-frigorifico-mendoza
```

### Con uv (recomendado)

```bash
uv sync
```

### Con pip

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Configuración

```bash
cp .env.example .env
```

Editá `.env` y cargá tu clave:

```env
ANTHROPIC_API_KEY=sk-ant-...
```

## Ejecución

Con uv:

```bash
uv run python -m src.motor
```

Con el venv activado (pip):

```bash
python -m src.motor
```

El script corre 5 mensajes de ejemplo (pedido, consulta de precio, mensaje ambiguo y fuera de alcance) e imprime el resultado de cada uno: estado, tokens, costo estimado y latencia.

## Estructura

```text
src/
  motor.py      # Orquestación, reintentos y métricas
  providers.py  # Cliente Anthropic
  prompts.py    # System / user prompts
  schemas.py    # Input/output Pydantic
```
