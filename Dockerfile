# Use Python 3.10
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy all files
COPY . /app

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port (not really needed for bot)
EXPOSE 8080

# Run the bot
CMD ["python", "bot.py"]

