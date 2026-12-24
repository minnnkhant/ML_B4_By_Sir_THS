# ML and DL Model Saving Formats


## 1. Comparison of 8 Model Saving Formats

| Format | Common Framework | What It Saves | Security |
|---|---|---|---|
| `.h5` | TensorFlow / Keras | Model architecture, weights, and training configuration | Use caution |
| `.ckpt` | TensorFlow / PyTorch | Model weights and/or training state | Depends on serialization |
| `.pkl` | Python / Scikit-learn | Python objects and ML models | High risk if untrusted |
| `.joblib` | Scikit-learn | ML models and Python objects | High risk if untrusted |
| `.skops` | Scikit-learn | ML models with safer inspection and loading | Safer |
| `.keras` | TensorFlow / Keras | Complete Keras model | Safer |
| `.safetensors` | PyTorch / Tensor frameworks | Tensor weights | Safer |
| `.onnx` | Multiple frameworks | Model computation graph and parameters | Safer |

**Important:** No format is 100% secure. Security depends on the serialization method, model source, and loading process.
