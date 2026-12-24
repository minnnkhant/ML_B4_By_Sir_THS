
#!/bin/bash
set -e


# Check that the SavedModel exists.
if [ ! -d "mnist_saved_model" ]; then
    echo "Error: mnist_saved_model directory not found."
    exit 1
fi


mkdir -p stubs/tensorflow_decision_forests
touch stubs/tensorflow_decision_forests/__init__.py

# Create output directory.
mkdir -p web/web_model


# PYTHONPATH makes Python find our stand-in package first.
PYTHONPATH=stubs poetry run tensorflowjs_converter \
    --input_format=tf_saved_model \
    --output_format=tfjs_graph_model \
    --signature_name=serving_default \
    --saved_model_tags=serve \
    mnist_saved_model \
    web/web_model

echo "Conversion completed!"
echo "Start a local web server with:"
echo "cd web && python3 -m http.server 8000"
echo "Then open http://localhost:8000"
