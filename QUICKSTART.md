# Quick Start Guide - MediMatch AI

Get up and running with MediMatch AI in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- Git
- pip package manager

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/pavankontham/MediMatch_AI.git
cd MediMatch_AI
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API keys
# You can use any text editor
notepad .env  # Windows
nano .env     # Linux/Mac
```

Add your API keys:
```env
SERPER_API_KEY=your_serper_api_key_here
GROQ_API_KEY=your_groq_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

**Get API Keys:**
- Serper: https://serper.dev
- Groq: https://groq.com
- Gemini: https://makersuite.google.com/app/apikey

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### 6. Open in Browser

Navigate to: `http://localhost:5000`

## First Steps

### Try These Examples

1. **Search for a Drug**
   - Go to "Drug Information" section
   - Search for "Aspirin" or "Ibuprofen"
   - Click "Search"

2. **Compare Drugs**
   - Go to "Drug Comparison" section
   - Enter "Aspirin" in first field
   - Enter "Ibuprofen" in second field
   - Click "VS"

3. **Visualize 3D Structure**
   - Go to "3D Molecular Structure"
   - Enter SMILES: `CC(=O)Oc1ccccc1C(=O)O` (Aspirin)
   - Click "Visualize 3D"

4. **Explore Knowledge Graph**
   - Click "Knowledge Graph" in navigation
   - Select "ASPIRIN" from dropdown
   - Click "Visualize Graph"

## Troubleshooting

### Issue: Module not found
**Solution:** Make sure you've activated the virtual environment and installed all dependencies.

```bash
pip install -r requirements.txt
```

### Issue: API errors
**Solution:** Check that your API keys are correctly set in the `.env` file.

### Issue: Data files missing
**Solution:** Some data files are not included due to size. See `data/README.md` for instructions.

### Issue: Port already in use
**Solution:** Change the port in `app.py` or stop the process using port 5000.

```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check out [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Review [CHANGELOG.md](CHANGELOG.md) for version history
- Explore the API endpoints in the README

## Need Help?

- Open an issue on GitHub
- Check existing issues for solutions
- Read the documentation

## Features Overview

✅ Drug search and information retrieval  
✅ Drug comparison with AI summaries  
✅ 3D molecular visualization  
✅ Target prediction using ML  
✅ Knowledge graph visualization  
✅ Research insights with AI  

Enjoy using MediMatch AI! 🚀

