# gRPC client for TF Serving (port 8500). Faster than REST for big inputs:
# tensors are sent as binary protobuf instead of JSON text.
#   pip install tensorflow-serving-api grpcio      (version should match your TensorFlow)
import time
import grpc
import numpy as np
import requests
import tensorflow as tf
from tensorflow_serving.apis import predict_pb2, prediction_service_pb2_grpc

data = np.load("../../model_conversion/mnist_test.npz")
x_test = data["x"].astype("float32")
y_test = data["y"]

channel = grpc.insecure_channel(
    "localhost:8500",
    options=[("grpc.max_send_message_length", 64 * 1024 * 1024),
             ("grpc.max_receive_message_length", 64 * 1024 * 1024)],
)
stub = prediction_service_pb2_grpc.PredictionServiceStub(channel)


def grpc_predict(images, version_label=None):
    request = predict_pb2.PredictRequest()
    request.model_spec.name = "mnist"
    request.model_spec.signature_name = "serving_default"
    if version_label is not None:
        request.model_spec.version_label = version_label      # or: request.model_spec.version.value = 1
    request.inputs["image"].CopyFrom(tf.make_tensor_proto(images, dtype=tf.float32))

    response = stub.Predict(request, timeout=10.0)            # always set a timeout
    class_ids = tf.make_ndarray(response.outputs["class_id"])
    probabilities = tf.make_ndarray(response.outputs["probabilities"])
    return class_ids, probabilities


class_ids, probabilities = grpc_predict(x_test[:5])
print("gRPC predicted:", class_ids, "true:", y_test[:5])

class_ids, probabilities = grpc_predict(x_test[:5], version_label="stable")
print("gRPC 'stable' label:", class_ids)

# ---- Speed: same 2000 images, REST vs gRPC, batches of 200 ----
def time_it(function):
    start_time = time.perf_counter()
    function()
    return time.perf_counter() - start_time

def run_grpc():
    for start in range(0, 2000, 200):
        grpc_predict(x_test[start:start + 200])

def run_rest():
    for start in range(0, 2000, 200):
        batch = x_test[start:start + 200].tolist()
        requests.post("http://localhost:8501/v1/models/mnist:predict", json={"instances": batch}).json()

run_grpc(); run_rest()        # warm up
print(f"REST : {time_it(run_rest):.3f} s for 2000 images")
print(f"gRPC : {time_it(run_grpc):.3f} s for 2000 images")

# ---- Error handling ----
try:
    grpc_predict(np.zeros((1, 3), dtype=np.float32))
except grpc.RpcError as error:
    print("gRPC error:", error.code(), "-", error.details()[:60])
