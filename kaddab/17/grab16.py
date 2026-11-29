# grab clean case-16 frames (no subtitles) for the «إجابة القضية ١٦» opening of case 17
import sys, os, runpy
sys.argv = ["ep.py"]
here = os.path.dirname(os.path.abspath(__file__))
g = runpy.run_path(os.path.join(here, "..", "16", "ep.py"), run_name="grab")
MET = g["MET"]; out = os.path.join(here, "c16")
for i, tt in enumerate([MET[0] + 0.2 + j * 0.12 for j in range(int((MET[1] - MET[0] - 0.4) / 0.12))]):
    g["frame"](tt).save(os.path.join(out, f"m{i:03d}.jpg"), quality=92)
print("MET", MET)
