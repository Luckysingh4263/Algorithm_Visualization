# AlgoViz
Python + Streamlit algorithm visualization engine.

## Algorithms
Dijkstra, A*, Union-Find, Segment Tree, Trie.

## Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

GIF export works with Pillow. MP4 export requires FFmpeg on PATH.

## Project
- `app.py` — Streamlit UI
- `algoviz/algorithms.py` — step generators
- `algoviz/exporters.py` — GIF/MP4 exporter
