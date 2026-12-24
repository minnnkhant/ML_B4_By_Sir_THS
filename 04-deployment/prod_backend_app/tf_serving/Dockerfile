# Build:  docker build -t mnist-serving:v2 .
# Run:    docker run -p 8500:8500 -p 8501:8501 mnist-serving:v2
FROM tensorflow/serving:latest

COPY models/ /models/

# For a GPUs server run with --gpus all
CMD ["--model_config_file=/models/models.config", \
     "--model_config_file_poll_wait_seconds=60", \
     "--allow_version_labels_for_unavailable_models=true", \
     "--enable_batching=true", \
     "--batching_parameters_file=/models/batching.config", \
     "--monitoring_config_file=/models/monitoring.config", \
     "--rest_api_num_threads=8"]
