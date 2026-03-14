
FROM ubuntu:latest

# Install necessary packages
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    xvfb \
    x11vnc \
    xorg \
    && rm -rf /var/lib/apt/lists/*

# Create the /repo directory
RUN mkdir /repo

# Set working directory
WORKDIR /repo

# Keep container running
CMD ["tail", "-f", "/dev/null"]