# Use the official Python image
FROM python:3.13-slim

# Set the working directory
WORKDIR /

# Install system dependencies
RUN apt-get update && apt-get install -y

# Copy the requirements file and install dependencies
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project structure to maintain module paths
COPY . .

# Expose port
EXPOSE 8000

# Run the app
CMD ["python", "app.py"]
