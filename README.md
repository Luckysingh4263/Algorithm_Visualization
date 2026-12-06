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

## Using your own example
Each algorithm's input section has a `.txt` upload box:
- Dijkstra / A*: one edge per line as `u v weight` (e.g. `A B 4`)
- Union-Find: first line is the elements, remaining lines are operations (`union 1 2`, `find 3`)
- Segment Tree: numbers on a single line
- Trie: one word per line

## Export
The export option appears at the **last step** of the algorithm (press ⏭ to jump there).
GIF export uses Pillow. MP4 export uses FFmpeg: either FFmpeg on your PATH, or the bundled one from the `imageio-ffmpeg` package (included in `requirements.txt`).

## Project
- `app.py` - Streamlit UI
- `algoviz/algorithms.py` - step generators
- `algoviz/exporters.py` - GIF/MP4 exporter