let model;

// Load TensorFlow.js model
async function loadModel() {
    try {
        model = await tf.loadGraphModel("./web_model/model.json"); // loadLayersModel or loadGraphModel

        document.getElementById("result").innerText =
            "Model loaded successfully!";

        document.getElementById("predictButton").disabled = false;

    } catch (error) {
        console.error(error);

        document.getElementById("result").innerText =
            "Error loading model. Check model path.";
    }
}

// Load uploaded image
document.getElementById("imageInput").addEventListener(
    "change",
    function (event) {

        const file = event.target.files[0];

        if (!file) return;

        const preview = document.getElementById("preview");

        preview.src = URL.createObjectURL(file);

        preview.onload = () => {
            document.getElementById("result").innerText =
                "Image ready. Click Predict Digit.";
        };
    }
);

// Predict digit
async function predictDigit() {

    const image = document.getElementById("preview");

    if (!model || !image.complete || !image.naturalWidth) {
        return;
    }

    const canvas = document.createElement("canvas");
    canvas.width = 28;
    canvas.height = 28;

    const ctx = canvas.getContext("2d");

    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, 28, 28);

    const scale = Math.min(
        24 / image.naturalWidth,
        24 / image.naturalHeight
    );

    const width = image.naturalWidth * scale;
    const height = image.naturalHeight * scale;

    ctx.drawImage(
        image,
        (28 - width) / 2,
        (28 - height) / 2,
        width,
        height
    );

    const imageData = ctx.getImageData(0, 0, 28, 28);
    const pixels = imageData.data;

    let grayscale = [];

    for (let i = 0; i < pixels.length; i += 4) {
        grayscale.push(
            0.299 * pixels[i] +
            0.587 * pixels[i + 1] +
            0.114 * pixels[i + 2]
        );
    }

    const average = grayscale.reduce(
        (sum, value) => sum + value, 0
    ) / grayscale.length;

    if (average > 127) {
        grayscale = grayscale.map(value => 255 - value);
    }

    const normalized = grayscale.map(value => value / 255);

    const inputTensor = tf.tensor4d(
        normalized,
        [1, 28, 28, 1]
    );

    let outputs = [];

    try {

        // Execute Graph Model
        const result = model.execute(inputTensor);

        outputs = Array.isArray(result) ? result : [result];

        console.log("Model outputs:", outputs);

        // Find the 10-class probability tensor
        const probabilityTensor = outputs.find(
            tensor =>
                tensor.rank === 2 &&
                tensor.shape[0] === 1 &&
                tensor.shape[1] === 10
        );

        if (!probabilityTensor) {
            throw new Error(
                "Could not find model output with shape [1, 10]"
            );
        }

        // Softmax is already included in your exported graph
        const scores = Array.from(
            await probabilityTensor.data()
        );

        console.log("Probabilities:", scores);

        if (!scores.every(Number.isFinite)) {
            throw new Error("Model returned invalid probabilities.");
        }

        const predictedDigit = scores.indexOf(
            Math.max(...scores)
        );

        const confidence = scores[predictedDigit] * 100;

        document.getElementById("result").innerText =
            `Predicted Digit: ${predictedDigit}`;

        document.getElementById("confidence").innerText =
            `Confidence: ${confidence.toFixed(2)}%`;

        document.getElementById("predictions").innerHTML =
            scores.map((score, digit) => `
                <p>Digit ${digit}: ${(score * 100).toFixed(2)}%</p>
            `).join("");

    } catch (error) {

        console.error("Prediction error:", error);

        document.getElementById("result").innerText =
            "Prediction failed: " + error.message;

    } finally {

        inputTensor.dispose();

        outputs.forEach(tensor => tensor.dispose());
    }
}
// Connect prediction button
document.getElementById("predictButton").addEventListener(
    "click",
    predictDigit
);

// Start application
loadModel();
