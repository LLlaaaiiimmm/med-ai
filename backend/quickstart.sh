#!/bin/bash

echo "🚀 Risk Monitor API - Quick Start"
echo "=================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from .env.example..."
    cp .env.example .env
    echo "⚠️  Please update .env with your configuration!"
fi

# Start Docker containers
echo "🐳 Starting Docker containers..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check if services are running
if docker-compose ps | grep -q "Up"; then
    echo "✅ Services are running!"
else
    echo "❌ Failed to start services. Check logs with: docker-compose logs"
    exit 1
fi

# Seed database
echo "🌱 Seeding database with sample data..."
docker-compose exec -T api python -m app.scripts.seed_database

echo ""
echo "🎉 Setup complete!"
echo ""
echo "📚 API Documentation: http://localhost:8000/api/v1/docs"
echo "🔍 Health Check: http://localhost:8000/health"
echo ""
echo "📧 Demo Login:"
echo "   Email: demo@riskmonitor.com"
echo "   Password: demo123456"
echo ""
echo "📝 Useful commands:"
echo "   docker-compose logs -f     # View logs"
echo "   docker-compose down        # Stop services"
echo "   docker-compose restart     # Restart services"
echo ""
