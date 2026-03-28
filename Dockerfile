# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .

# Set an environment variable for Python to find the local modules
ENV PYTHONPATH="${PYTHONPATH}:/app"

# Command to run the baseline test (can be changed to a server script)
CMD ["python", "baseline_agent.py"]
