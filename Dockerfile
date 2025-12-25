# Use Playwright's official Python image which comes with browsers pre-installed
FROM mcr.microsoft.com/playwright/python:v1.57.0-jammy

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Allure CLI
RUN apt-get update && apt-get install -y default-jre wget && \
    wget -q -O allure.tgz https://github.com/allure-framework/allure2/releases/download/2.24.0/allure-2.24.0.tgz && \
    tar -xzf allure.tgz && \
    mv allure-2.24.0 /opt/allure && \
    ln -s /opt/allure/bin/allure /usr/local/bin/allure && \
    rm allure.tgz && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Copy project files
COPY . .

# Set environment variables
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

# Create directory for Allure results
RUN mkdir -p allure-results

# Generate single HTML report file and copy to host/allure-results folder
CMD ["sh", "-c", "\
    pytest --alluredir=allure-json && \
    TIMESTAMP=$(date +%Y%m%d_%H%M%S) && \
    allure generate allure-json --clean --single-file --output allure-report && \
    echo \"Report generated successfully\" && \
    if [ -d \"/host-results\" ]; then \
        mkdir -p /host-results/allure-results && \
        cp allure-report/index.html \"/host-results/allure-results/allure-report-${TIMESTAMP}.html\" && \
        echo \"Report copied to: allure-results/allure-report-${TIMESTAMP}.html\" && \
        ls -la /host-results/allure-results/*.html; \
    else \
        echo 'Host volume not mounted - report saved locally in container'; \
    fi \
"]
