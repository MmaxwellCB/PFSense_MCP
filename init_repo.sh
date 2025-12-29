#!/bin/bash

# pfSense Monitor - GitHub Repository Initialization Script
# This script helps you set up the repository and push to GitHub

echo "🚀 pfSense Monitor - GitHub Repository Setup"
echo "============================================="

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're already in a git repository
if [ -d ".git" ]; then
    echo "📁 Git repository already exists."
    read -p "Do you want to continue? This will add files to the existing repo. (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 1
    fi
else
    echo "📁 Initializing new Git repository..."
    git init
fi

# Create config.json from example if it doesn't exist
if [ ! -f "config.json" ]; then
    echo "📝 Creating config.json from example..."
    cp config.example.json config.json
    echo "⚠️  Please edit config.json with your actual credentials before running the monitor."
fi

# Add all files to git
echo "📦 Adding files to Git..."
git add .

# Check if there are any changes to commit
if git diff --staged --quiet; then
    echo "ℹ️  No changes to commit."
else
    # Commit the files
    echo "💾 Committing files..."
    git commit -m "Initial commit: pfSense Monitor Agent

- Add pfSense CPU and load monitoring
- Add Gmail alert system with cooldown
- Add interactive setup script
- Add systemd service support
- Add Docker support with compose file
- Add comprehensive documentation
- Add CI/CD pipeline with GitHub Actions"
fi

# Get GitHub repository URL
echo ""
echo "🔗 GitHub Repository Setup"
echo "Please create a new repository on GitHub first, then provide the URL."
echo "Example: https://github.com/yourusername/pfsense-monitor.git"
echo ""
read -p "Enter your GitHub repository URL: " repo_url

if [ -z "$repo_url" ]; then
    echo "❌ No repository URL provided. You can add it later with:"
    echo "   git remote add origin <your-repo-url>"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    exit 0
fi

# Add remote origin
echo "🔗 Adding remote origin..."
if git remote get-url origin &> /dev/null; then
    echo "Remote origin already exists. Updating..."
    git remote set-url origin "$repo_url"
else
    git remote add origin "$repo_url"
fi

# Set main branch
echo "🌿 Setting main branch..."
git branch -M main

# Push to GitHub
echo "⬆️  Pushing to GitHub..."
if git push -u origin main; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
    echo "🎉 Your pfSense Monitor repository is now on GitHub!"
    echo "Repository URL: $repo_url"
    echo ""
    echo "Next steps:"
    echo "1. Edit config.json with your pfSense and Gmail credentials"
    echo "2. Run: python3 setup.py"
    echo "3. Start monitoring: python3 pfsense_monitor.py"
    echo ""
    echo "📚 Documentation:"
    echo "- README.md - Overview and quick start"
    echo "- docs/INSTALLATION.md - Detailed installation guide"
    echo "- docs/CONFIGURATION.md - Configuration options"
    echo "- CONTRIBUTING.md - How to contribute"
else
    echo ""
    echo "❌ Failed to push to GitHub."
    echo "Please check:"
    echo "1. Repository URL is correct"
    echo "2. You have write access to the repository"
    echo "3. Repository exists on GitHub"
    echo ""
    echo "You can try pushing manually:"
    echo "   git push -u origin main"
fi