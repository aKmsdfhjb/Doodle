"""Run the existing CNN Doodle notebook when its saved model is missing."""
from pathlib import Path
import subprocess, sys
ROOT=Path(__file__).resolve().parent
model=ROOT/"models/doodle_model.keras"
if model.is_file() and model.stat().st_size>1000:
    print("A trained Doodle model already exists.")
    raise SystemExit(0)
required=[ROOT/"quickdraw_data"/(name+".npy") for name in ("eye","dog","face","apple","cookie")]
missing=[str(p.relative_to(ROOT)) for p in required if not p.is_file() or p.stat().st_size<100]
if missing:
    raise SystemExit("Training data is missing: "+", ".join(missing)+". Place the five QuickDraw .npy files in quickdraw_data/ before training.")
subprocess.run([sys.executable,"-m","jupyter","nbconvert","--to","notebook","--execute","--inplace","src/CNN Doodle.ipynb"],cwd=ROOT,check=True)
if not model.is_file() or model.stat().st_size<1000:
    raise SystemExit("Notebook ran but did not produce models/doodle_model.keras.")
print("CNN model saved successfully.")
