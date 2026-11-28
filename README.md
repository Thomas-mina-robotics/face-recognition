# Face Recognition

**[Open the webcam demo](https://thomas-mina-robotics.github.io/face-recognition/)**

1. Add a name and a clear reference photo for each person you want to recognize. Use one face per photo and up to three photos in total. Use the same name for multiple photos of the same person.
2. Select **Load references**. The page reports which photo to replace if it detects zero faces or multiple faces.
3. Select **Start camera** and grant permission. Each detected face is labeled with the closest matching name or **Unknown**. Use **Stop camera** to turn off the stream and **Clear** to remove the references.

The browser processes images and webcam frames locally. The reference descriptors stay in memory for this session. The demo downloads runtime code and model weights from jsDelivr.

## How matching works

[face-api.js](https://github.com/justadudewhohacks/face-api.js) detects faces and computes their descriptors. [Pyodide](https://pyodide.org/) runs [recognition.py](recognition.py) in the tab. The Python matcher uses Euclidean distance and rejects matches that are too far from a reference or too close to a second name. These thresholds are demo defaults. Lighting, camera angle, and similar-looking faces can affect the result.

## Run locally

From the cloned repository, run:

```sh
python3 -m http.server 8000
```

Open [localhost:8000](http://localhost:8000). Internet access is needed for the runtime and model downloads. The matcher itself uses Python's standard library.
