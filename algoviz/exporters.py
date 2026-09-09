import io,json,tempfile
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation,PillowWriter
def export_animation(steps,algorithm,fmt="gif",fps=4):
    fig,ax=plt.subplots(figsize=(10,6))
    def draw(i):
        ax.clear();ax.axis("off");s=steps[i]
        ax.text(.02,.92,algorithm,fontsize=22,weight="bold",transform=ax.transAxes)
        ax.text(.02,.84,f"Step {i+1}/{len(steps)} — {s['action']}",fontsize=14,transform=ax.transAxes)
        ax.text(.02,.74,s["description"],fontsize=12,wrap=True,transform=ax.transAxes)
        st=json.dumps(s["state"],indent=2,default=str);ax.text(.02,.62,st[:1800],fontsize=8,family="monospace",transform=ax.transAxes,va="top")
        ax.text(.02,.04,f"Time: {s['complexity']['time']} | Space: {s['complexity']['space']}",transform=ax.transAxes)
    anim=FuncAnimation(fig,draw,frames=len(steps),interval=1000/fps)
    if fmt=="gif":
        b=io.BytesIO();anim.save(b,writer=PillowWriter(fps=fps),format="gif");plt.close(fig);return b.getvalue()
    from matplotlib.animation import FFMpegWriter
    p=Path(tempfile.mktemp(suffix=".mp4"));anim.save(p,writer=FFMpegWriter(fps=fps));data=p.read_bytes();p.unlink();plt.close(fig);return data
