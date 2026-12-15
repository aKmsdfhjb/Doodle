# Doodle CNN Dashboard

A lightweight Node.js server and plain HTML/CSS/JavaScript interface. The Node server invokes a small Python/TensorFlow inference script to load the existing CNN artifact.

## Run

```bash
python -m pip install numpy pillow tensorflow jupyter nbconvert
node dashboard/server.js
```

Open http://localhost:3000.

## Model setup

The dashboard uses `models/doodle_model.keras`. If it is missing and all five data files are present, the Node server runs `python train_model.py`, which executes the existing `src/CNN Doodle.ipynb` notebook once.

Required files:

- `quickdraw_data/eye.npy`
- `quickdraw_data/dog.npy`
- `quickdraw_data/face.npy`
- `quickdraw_data/apple.npy`
- `quickdraw_data/cookie.npy`

The notebook and dashboard use the same class order: Eye, Dog, Face, Apple, Cookie. Input images are converted to grayscale and resized to 28×28. This is a QuickDraw sketch classifier; camera input should be used to capture a drawing, not as a general object/photo classifier.

Folder and multi-file batches accept up to 100 images per request.
