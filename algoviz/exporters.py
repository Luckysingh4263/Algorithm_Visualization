import importlib
import json
import os
import shutil
import tempfile

import matplotlib
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.figure import Figure  # Figure is used directly, so no pyplot or backend setup is needed


def _setup_ffmpeg():
    """Use FFmpeg from PATH if available, otherwise the bundled one from imageio-ffmpeg (pip)."""
    if shutil.which("ffmpeg"):
        return True
    try:
        imageio_ffmpeg = importlib.import_module("imageio_ffmpeg")
        matplotlib.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
        return True
    except ImportError:
        return False


def export_animation(steps, algorithm, fmt="gif", fps=4):
    if fmt == "mp4" and not _setup_ffmpeg():
        raise RuntimeError("MP4 export requires FFmpeg. Run this in a terminal: "
                           "pip install imageio-ffmpeg  (then restart the app), or choose GIF instead.")

    fig = Figure(figsize=(10, 6))
    ax = fig.subplots()

    def draw(i):
        ax.clear()
        ax.axis("off")
        s = steps[i]
        ax.text(.02, .92, algorithm, fontsize=22, weight="bold", transform=ax.transAxes)
        ax.text(.02, .84, f"Step {i+1}/{len(steps)} - {s['action']}", fontsize=14, transform=ax.transAxes)
        ax.text(.02, .74, s["description"], fontsize=12, wrap=True, transform=ax.transAxes)
        state_txt = json.dumps(s["state"], indent=2, default=str)
        ax.text(.02, .62, state_txt[:1800], fontsize=8, family="monospace",
                transform=ax.transAxes, va="top")
        ax.text(.02, .04, f"Time: {s['complexity']['time']} | Space: {s['complexity']['space']}",
                transform=ax.transAxes)

    anim = FuncAnimation(fig, draw, frames=len(steps), interval=1000 / fps)
    fd, path = tempfile.mkstemp(suffix=".gif" if fmt == "gif" else ".mp4")
    os.close(fd)
    try:
        writer = PillowWriter(fps=fps) if fmt == "gif" else FFMpegWriter(fps=fps)
        anim.save(path, writer=writer)
        with open(path, "rb") as f:
            return f.read()
    finally:
        if os.path.exists(path):
            os.remove(path)