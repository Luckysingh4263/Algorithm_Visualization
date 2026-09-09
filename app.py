import streamlit as st
from algoviz.algorithms import *
from algoviz.exporters import export_animation
st.set_page_config(page_title="AlgoViz",page_icon="🧠",layout="wide")
st.title("🧠 AlgoViz")
st.caption("Interactive algorithm visualization engine for competitive programming.")
if "steps" not in st.session_state: st.session_state.steps=[]
if "i" not in st.session_state: st.session_state.i=0
alg=st.sidebar.selectbox("Algorithm",["Dijkstra","A* Pathfinding","Union-Find","Segment Tree","Trie"])
st.sidebar.subheader("Playback")
c1,c2,c3,c4=st.sidebar.columns(4)
if c1.button("⏮"): st.session_state.i=0
if c2.button("◀"): st.session_state.i=max(0,st.session_state.i-1)
if c3.button("▶"): st.session_state.i=min(max(0,len(st.session_state.steps)-1),st.session_state.i+1)
if c4.button("⏭"): st.session_state.i=max(0,len(st.session_state.steps)-1)
def run(steps): st.session_state.steps=steps; st.session_state.i=0
st.header("Input")
if alg in ["Dijkstra","A* Pathfinding"]:
    edges=st.text_area("Edges: u v weight","A B 4, A C 2, B C 1, B D 5, C D 8, C E 10, D E 2")
    nodes=st.text_input("Nodes","A B C D E").split()
    a,b=st.columns(2); start=a.text_input("Start","A"); goal=b.text_input("End","E")
    if st.button("Generate",type="primary"):
        e=parse_edges(edges); pos={n:(j%5,-j//5) for j,n in enumerate(nodes)}
        run(dijkstra_steps(nodes,e,start) if alg=="Dijkstra" else astar_steps(nodes,e,start,goal,pos))
elif alg=="Union-Find":
    elems=st.text_input("Elements","1 2 3 4 5 6")
    ops=st.text_area("Operations","union 1 2\nunion 2 3\nfind 3\nunion 4 5\nunion 3 5\nfind 5")
    if st.button("Generate",type="primary"): run(union_find_steps([int(x) for x in elems.split()],[x.split() for x in ops.splitlines() if x.strip()]))
elif alg=="Segment Tree":
    arr=st.text_input("Array","2 1 5 3 4 7 6 8"); op=st.selectbox("Operation",["sum","min","max"])
    q1=st.number_input("Left",0); q2=st.number_input("Right",0)
    if st.button("Generate",type="primary"): run(segment_tree_steps([int(x) for x in arr.split()],op,int(q1),int(q2)))
else:
    words=st.text_area("Words","apple\napp\napply\nbat\nball")
    if st.button("Generate",type="primary"): run(trie_steps([x.strip() for x in words.splitlines() if x.strip()]))
if st.session_state.steps:
    s=st.session_state.steps[st.session_state.i]
    st.header(f"Step {st.session_state.i+1} / {len(st.session_state.steps)}")
    st.progress((st.session_state.i+1)/len(st.session_state.steps))
    st.success(f"{s['action']}: {s['description']}")
    st.json(s["state"])
    cp=s["complexity"]; x,y,z=st.columns(3); x.metric("Time",cp["time"]); y.metric("Space",cp["space"]); z.metric("Recorded steps",len(st.session_state.steps))
    st.caption(cp["comparison"])
    st.subheader("Export")
    fmt=st.selectbox("Format",["GIF","MP4"])
    if st.button("Create export"):
        try:
            data=export_animation(st.session_state.steps,alg,fmt.lower(),4)
            st.download_button("Download",data,f"algoviz_{alg.lower().replace(' ','_')}.{fmt.lower()}", "image/gif" if fmt=="GIF" else "video/mp4")
        except Exception as e: st.error(str(e))
