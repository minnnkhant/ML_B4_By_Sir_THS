# REST client for TF Serving.   pip install requests numpy
import json
import time
import numpy as np
import requests

SERVER = "http://localhost:8501"

data = np.load("../../model_conversion/mnist_test.npz")
x_test = data["x"].astype("float32")      # raw 0-255 pixels, [N, 28, 28, 1]
y_test = data["y"]

# ---- 1. Is the model up? Which versions are loaded? ----
status = requests.get(SERVER + "/v1/models/mnist").json()
for version in status["model_version_status"]:
    print("version", version["version"], "->", version["state"])

# ---- 2. Metadata: input/output names, shapes, dtypes (what the client must send) ----
metadata = requests.get(SERVER + "/v1/models/mnist/metadata").json()
signature = metadata["metadata"]["signature_def"]["signature_def"]["serving_default"]
print("inputs :", list(signature["inputs"].keys()))
print("outputs:", list(signature["outputs"].keys()))

# ---- 3. Predict ("instances" = row format, one entry per image) ----
payload = {"signature_name": "serving_default", "instances": x_test[:5].tolist()}
response = requests.post(SERVER + "/v1/models/mnist:predict", json=payload)
response.raise_for_status()
predictions = response.json()["predictions"]
for prediction, true_label in zip(predictions, y_test[:5]):
    print("predicted", prediction["class_id"], "true", true_label,
          "confidence", round(max(prediction["probabilities"]), 4))

# ---- 4. Call a specific version, or a label ----
url_version = SERVER + "/v1/models/mnist/versions/1:predict"
url_label = SERVER + "/v1/models/mnist/labels/canary:predict"
for url in [url_version, url_label]:
    result = requests.post(url, json={"instances": x_test[:1].tolist()}).json()
    print(url.split("/v1/")[1], "->", result["predictions"][0]["class_id"])

# ---- 5. Accuracy on 1000 images, sent in batches of 100 ----
correct = 0
start_time = time.perf_counter()
for start in range(0, 1000, 100):
    batch = x_test[start:start + 100]
    result = requests.post(SERVER + "/v1/models/mnist:predict", json={"instances": batch.tolist()}).json()
    for i, prediction in enumerate(result["predictions"]):
        if prediction["class_id"] == y_test[start + i]:
            correct = correct + 1
elapsed = time.perf_counter() - start_time
print("REST accuracy on 1000 images:", correct / 1000, f"({elapsed:.2f} s)")

# ---- 6. Errors come back as JSON with an "error" field ----
bad = requests.post(SERVER + "/v1/models/mnist:predict", json={"instances": [[1, 2, 3]]})
print("bad request ->", bad.status_code, bad.json()["error"][:80])
