import streamlit as st
from algoviz.algorithms import *
from algoviz.exporters import export_animation

st.set_page_config(page_title="AlgoViz", page_icon="🧠", layout="wide")
st.title("🧠 AlgoViz")
st.caption("Interactive algorithm visualization engine for competitive programming.")

if "steps" not in st.session_state: st.session_state.steps = []
if "i" not in st.session_state: st.session_state.i = 0
if "alg" not in st.session_state: st.session_state.alg = None
if "export" not in st.session_state: st.session_state.export = None

alg = st.sidebar.selectbox("Algorithm", ["Dijkstra", "A* Pathfinding", "Union-Find", "Segment Tree", "Trie"])

st.sidebar.subheader("Playback")
c1, c2, c3, c4 = st.sidebar.columns(4)
if c1.button("⏮"): st.session_state.i = 0
if c2.button("◀"): st.session_state.i = max(0, st.session_state.i - 1)
if c3.button("▶"): st.session_state.i = min(max(0, len(st.session_state.steps) - 1), st.session_state.i + 1)
if c4.button("⏭"): st.session_state.i = max(0, len(st.session_state.steps) - 1)


def run(steps):
    st.session_state.steps = steps
    st.session_state.i = 0
    st.session_state.alg = alg
    st.session_state.export = None


def file_or_default(label, default, key):
    """Return the uploaded .txt content if the user uploaded a file, otherwise the default example."""
    up = st.file_uploader(label, type=["txt"], key=key)
    return up.getvalue().decode("utf-8").strip() if up else default


st.header("Input")

if alg in ["Dijkstra", "A* Pathfinding"]:
    e_text = file_or_default("Graph file (.txt, one edge per line: u v weight)",
                             "A B 4, A C 2, B C 1, B D 5, C D 8, C E 10, D E 2", "up_graph")
    edges = st.text_area("Edges: u v weight", e_text)
    extra = st.text_input("Extra nodes (optional, nodes without edges)", "")
    a, b = st.columns(2)
    start = a.text_input("Start", "A")
    goal = b.text_input("End", "E")
    if st.button("Generate", type="primary"):
        try:
            e = parse_edges(edges)
            nodes = []
            for u, v, _ in e:
                for n in (u, v):
                    if n not in nodes: nodes.append(n)
            for n in extra.split():
                if n not in nodes: nodes.append(n)
            if start not in nodes: raise ValueError(f"Start node '{start}' is not in the graph.")
            if alg != "Dijkstra" and goal not in nodes: raise ValueError(f"End node '{goal}' is not in the graph.")
            pos = {n: (j % 5, -(j // 5)) for j, n in enumerate(nodes)}
            run(dijkstra_steps(nodes, e, start) if alg == "Dijkstra" else astar_steps(nodes, e, start, goal, pos))
        except Exception as ex:
            st.error(f"Invalid input: {ex}  (expected format: u v weight, e.g. A B 4)")

elif alg == "Union-Find":
    txt = file_or_default("File (.txt): first line = elements, remaining lines = operations",
                          "1 2 3 4 5 6\nunion 1 2\nunion 2 3\nfind 3\nunion 4 5\nunion 3 5\nfind 5", "up_uf")
    lines = txt.splitlines() or [""]
    elems = st.text_input("Elements", lines[0])
    ops = st.text_area("Operations", "\n".join(lines[1:]))
    if st.button("Generate", type="primary"):
        try:
            el = [int(x) for x in elems.split()]
            op_list = [x.split() for x in ops.splitlines() if x.strip()]
            for o in op_list:
                if o[0].lower() not in ("find", "union"): raise ValueError(f"Unknown operation '{o[0]}'")
                for x in o[1:]:
                    if int(x) not in el: raise ValueError(f"Element {x} is not in the elements list.")
            run(union_find_steps(el, op_list))
        except Exception as ex:
            st.error(f"Invalid input: {ex}")

elif alg == "Segment Tree":
    arr_text = file_or_default("Array file (.txt, numbers on a single line)", "2 1 5 3 4 7 6 8", "up_seg")
    arr = st.text_input("Array", arr_text)
    op = st.selectbox("Operation", ["sum", "min", "max"])
    q1 = st.number_input("Left", 0, step=1)
    q2 = st.number_input("Right", 0, step=1)
    if st.button("Generate", type="primary"):
        try:
            a_list = [int(x) for x in arr.split()]
            if not a_list: raise ValueError("The array is empty.")
            if not (0 <= q1 <= q2 < len(a_list)): raise ValueError(f"Left and Right must satisfy 0 <= Left <= Right < {len(a_list)}.")
            run(segment_tree_steps(a_list, op, int(q1), int(q2)))
        except Exception as ex:
            st.error(f"Invalid input: {ex}")

else:
    w_text = file_or_default("Words file (.txt, one word per line)", "apple\napp\napply\nbat\nball", "up_trie")
    words = st.text_area("Words", w_text)
    if st.button("Generate", type="primary"):
        w = [x.strip() for x in words.splitlines() if x.strip()]
        if w: run(trie_steps(w))
        else: st.error("Enter at least one word.")

# Show steps only if they belong to the selected algorithm (hides stale steps after switching)
if st.session_state.steps and st.session_state.alg == alg:
    s = st.session_state.steps[st.session_state.i]
    st.header(f"Step {st.session_state.i + 1} / {len(st.session_state.steps)}")
    st.progress((st.session_state.i + 1) / len(st.session_state.steps))
    st.success(f"{s['action']}: {s['description']}")
    st.json(s["state"])
    cp = s["complexity"]
    x, y, z = st.columns(3)
    x.metric("Time", cp["time"])
    y.metric("Space", cp["space"])
    z.metric("Recorded steps", len(st.session_state.steps))
    st.caption(cp["comparison"])

    # Export is shown only at the end of the algorithm (last step)
    if st.session_state.i == len(st.session_state.steps) - 1:
        st.subheader("Export")
        fmt = st.selectbox("Format", ["GIF", "MP4"])
        if st.button("Create export"):
            with st.spinner("Creating export..."):
                try:
                    st.session_state.export = export_animation(
                        st.session_state.steps, st.session_state.alg, fmt.lower(), 4)
                    st.session_state.export_fmt = fmt
                except Exception as ex:
                    st.session_state.export = None
                    st.error(str(ex))
        if st.session_state.get("export"):
            f = st.session_state.export_fmt
            st.download_button("Download", st.session_state.export,
                               f"algoviz_{st.session_state.alg.lower().replace(' ', '_')}.{f.lower()}",
                               "image/gif" if f == "GIF" else "video/mp4")
    else:
        st.info("The export option appears at the last step. Press ⏭ to jump there.")

# Run: py -m streamlit run app.py