"""CNN image inference adapter. Images arrive as base64 data URLs."""
import base64, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
CLASSES=["Eye","Dog","Face","Apple","Cookie"]
def main():
    model_path=ROOT/"models/doodle_model.keras"
    if not model_path.is_file() or model_path.stat().st_size<1000:
        raise RuntimeError("A valid saved CNN is unavailable. Add quickdraw_data/{eye,dog,face,apple,cookie}.npy and run python train_model.py to execute the existing notebook.")
    import tensorflow as tf
    model=tf.keras.models.load_model(model_path)
    payload=json.load(sys.stdin); output=[]
    for item in payload.get("images",[]):
        raw=item.get("data","").split(",",1)[-1]
        image=Image.open(io.BytesIO(base64.b64decode(raw))).convert("L").resize((28,28))
        array=np.asarray(image,dtype=np.float32)/255.0
        scores=model.predict(array.reshape(1,28,28,1),verbose=0)[0]
        if len(scores)!=len(CLASSES): raise RuntimeError("CNN output does not match the five notebook classes.")
        index=int(np.argmax(scores))
        output.append({"name":item.get("name","image"),"prediction":CLASSES[index],"score":float(scores[index]),"scores":{name:float(score) for name,score in zip(CLASSES,scores)}})
    print(json.dumps({"count":len(output),"results":output}))
if __name__=="__main__":
    try: main()
    except Exception as exc: print(json.dumps({"error":str(exc)}))
