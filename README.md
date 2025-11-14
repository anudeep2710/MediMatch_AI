# 🧬 MediMatch AI - Drug Discovery Platform

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**An AI-powered drug discovery platform for molecular analysis, comparison, and knowledge graph visualization**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-endpoints) • [Contributing](#-contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🔬 Overview

**MediMatch AI** is a comprehensive drug discovery platform that leverages artificial intelligence and machine learning to provide:

- **Drug Information Retrieval**: Search and analyze pharmaceutical compounds
- **Molecular Comparison**: Compare drugs based on chemical properties and biological targets
- **3D Visualization**: Interactive 3D molecular structure viewer
- **Target Prediction**: AI-powered biological target prediction using similarity analysis
- **Knowledge Graph**: Visual representation of drug-disease-target relationships
- **Research Insights**: Real-time literature search and AI-generated summaries

This platform is designed for researchers, pharmaceutical scientists, and healthcare professionals to accelerate drug discovery and analysis.

---

## ✨ Features

### 🔍 Drug Information Search
- Search drugs by name or SMILES notation
- Comprehensive property display (LogP, PSA, solubility, etc.)
- Target and mechanism of action information
- Clinical development phase tracking

### ⚖️ Drug Comparison
- Side-by-side comparison of two drugs
- Property-based analysis
- AI-generated comparison summaries
- Visual property badges

### 🧪 3D Molecular Visualization
- Interactive 3D structure viewer powered by 3Dmol.js
- Multiple rendering styles (stick, sphere, cartoon)
- Rotation and zoom controls
- SMILES to 3D structure conversion using RDKit

### 🎯 Target Prediction
- Machine learning-based target prediction
- Similarity analysis using Morgan fingerprints
- Confidence scoring
- Similar drug recommendations

### 🕸️ Knowledge Graph Visualization
- Interactive network visualization
- Drug-target-disease relationships
- Customizable node count
- Powered by PyVis and NetworkX

### 📚 Research Insights
- Real-time PubMed and arXiv search
- AI-generated research summaries using Groq LLM
- Source attribution and links
- Clinical trial information

---

## 🛠️ Technology Stack

### Backend
- **Flask** - Web framework
- **Python 3.8+** - Core programming language
- **RDKit** - Chemistry toolkit for molecular operations
- **Pandas** - Data manipulation and analysis

### Machine Learning
- **Transformers** - Hugging Face transformers library
- **PyTorch** - Deep learning framework
- **PEFT** - Parameter-Efficient Fine-Tuning
- **Sentence Transformers** - Semantic embeddings
- **FAISS** - Vector similarity search

### APIs & Services
- **Groq API** - Fast LLM inference
- **Google Gemini** - AI text generation
- **Serper API** - Web search integration

### Visualization
- **3Dmol.js** - 3D molecular visualization
- **PyVis** - Network graph visualization
- **NetworkX** - Graph data structures
- **Bootstrap 5** - Responsive UI framework

### Data Processing
- **NumPy** - Numerical computing
- **scikit-learn** - Machine learning utilities

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/pavankontham/MediMatch_AI.git
cd MediMatch_AI
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API keys
# SERPER_API_KEY=your_key_here
# GROQ_API_KEY=your_key_here
# GEMINI_API_KEY=your_key_here
```

### Step 5: Prepare Data Files
Place your data files in the `data/` directory:
- `cleaned_clinical_drugs_dataset.csv`
- `pharmasage_kg_triples_cleaned.csv`
- (Optional) FAISS index files for RAG functionality

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# Required API Keys
SERPER_API_KEY=your_serper_api_key
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key

# Optional Model Paths
DRUGBOT_LORA_ADAPTER=drugbot-distilgpt2-lora-checkpoints/epoch1_model
KG_FAISS_INDEX=data/kg_faiss_index.faiss
KG_FAISS_META=data/kg_faiss_metadata.pkl
```

### API Key Setup

1. **Serper API**: Get your key from [serper.dev](https://serper.dev)
2. **Groq API**: Sign up at [groq.com](https://groq.com)
3. **Gemini API**: Get your key from [Google AI Studio](https://makersuite.google.com/app/apikey)

---

## 🚀 Usage

### Running the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Accessing the Platform

1. Open your browser and navigate to `http://localhost:5000`
2. Use the navigation menu to access different features
3. Try searching for drugs like "Aspirin", "Ibuprofen", or "Metformin"

### Example Workflows

#### Search for a Drug
1. Go to the "Drug Information" section
2. Enter a drug name (e.g., "Aspirin")
3. Click "Search" to view properties
4. Click "Predict Target" for AI predictions
5. Click "Get Insights" for research summaries

#### Compare Two Drugs
1. Navigate to the "Drug Comparison" section
2. Enter two drug names
3. Click "VS" to compare
4. View side-by-side comparison and AI summary

#### Visualize 3D Structure
1. Go to "3D Molecular Structure"
2. Enter a SMILES string (e.g., `CC(=O)Oc1ccccc1C(=O)O` for Aspirin)
3. Click "Visualize 3D"
4. Use controls to change rendering style

#### Explore Knowledge Graph
1. Click "Knowledge Graph" in the navigation
2. Select or enter a drug name
3. Adjust max relations slider
4. Click "Visualize Graph"
5. Interact with the network visualization

---

## 🔌 API Endpoints

### Drug Information

#### GET `/api/drugs`
Get list of all available drugs
```bash
curl http://localhost:5000/api/drugs
```

#### GET `/api/drug/<drug_name>`
Get detailed information about a specific drug
```bash
curl http://localhost:5000/api/drug/aspirin
```

#### GET `/api/search_drug?query=<query>`
Search for a drug by name or SMILES
```bash
curl http://localhost:5000/api/search_drug?query=aspirin
```

### Drug Comparison

#### GET `/api/compare_drugs?drug1=<name1>&drug2=<name2>`
Compare two drugs
```bash
curl "http://localhost:5000/api/compare_drugs?drug1=aspirin&drug2=ibuprofen"
```

### Molecular Visualization

#### POST `/api/molblock`
Convert SMILES to MOL block for 3D visualization
```bash
curl -X POST http://localhost:5000/api/molblock \
  -H "Content-Type: application/json" \
  -d '{"smiles": "CC(=O)Oc1ccccc1C(=O)O"}'
```

### Target Prediction

#### POST `/api/predict_target`
Predict biological targets for a molecule
```bash
curl -X POST http://localhost:5000/api/predict_target \
  -H "Content-Type: application/json" \
  -d '{"smiles": "CC(=O)Oc1ccccc1C(=O)O", "drug_name": "aspirin"}'
```

### Research Insights

#### POST `/api/insights`
Get AI-generated research insights
```bash
curl -X POST http://localhost:5000/api/insights \
  -H "Content-Type: application/json" \
  -d '{"drug_name": "aspirin"}'
```

---

## 📁 Project Structure

```
MediMatch_AI/
│
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── .env.example                    # Example environment variables
├── .gitignore                      # Git ignore rules
├── README.md                       # Project documentation
│
├── data/                           # Data files
│   ├── cleaned_clinical_drugs_dataset.csv
│   ├── pharmasage_kg_triples_cleaned.csv
│   ├── pharmasage_rag_facts.csv
│   ├── formatted_data.jsonl
│   ├── kg_faiss_index.faiss       # FAISS vector index
│   └── kg_faiss_metadata.pkl      # FAISS metadata
│
├── templates/                      # HTML templates
│   ├── index.html                  # Main page
│   └── visualize_kg.html          # Knowledge graph page
│
├── static/                         # Static files
│   └── *.html                      # Generated graph visualizations
│
├── lib/                            # External libraries
│   ├── bindings/
│   ├── tom-select/
│   └── vis-9.1.2/
│
└── notebooks/                      # Jupyter notebooks (development)
    ├── data.ipynb
    ├── kg.ipynb
    ├── fiassrag1.ipynb
    ├── finetuneepoch1.ipynb
    ├── pubmedrag.ipynb
    └── tokenising.ipynb
```

---

## 📸 Screenshots

### Main Dashboard
![Dashboard](https://via.placeholder.com/800x400?text=Drug+Discovery+Dashboard)

### Drug Comparison
![Comparison](https://via.placeholder.com/800x400?text=Drug+Comparison+View)

### 3D Molecular Viewer
![3D Viewer](https://via.placeholder.com/800x400?text=3D+Molecular+Visualization)

### Knowledge Graph
![Knowledge Graph](https://via.placeholder.com/800x400?text=Knowledge+Graph+Visualization)

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Reporting Bugs
- Use the GitHub Issues tab
- Describe the bug in detail
- Include steps to reproduce
- Add screenshots if applicable

### Suggesting Features
- Open a feature request issue
- Explain the use case
- Describe the expected behavior

### Pull Requests
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guide
- Add comments for complex logic
- Update documentation
- Test your changes thoroughly

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **RDKit** - Open-source cheminformatics toolkit
- **Hugging Face** - Transformers and model hosting
- **3Dmol.js** - 3D molecular visualization library
- **PyVis** - Network visualization
- **Bootstrap** - UI framework
- **Flask** - Web framework
- **Groq** - Fast LLM inference
- **Google Gemini** - AI capabilities

---

## 👨‍💻 Author

**Pavan Kontham**

- GitHub: [@pavankontham](https://github.com/pavankontham)
- Project Link: [https://github.com/pavankontham/MediMatch_AI](https://github.com/pavankontham/MediMatch_AI)

---

## 📞 Support

For support, please:
- Open an issue on GitHub
- Check existing documentation
- Review closed issues for solutions

---

## 🔮 Future Enhancements

- [ ] Add user authentication and profiles
- [ ] Implement drug-drug interaction checker
- [ ] Add ADMET property predictions
- [ ] Integrate more molecular databases
- [ ] Add export functionality (PDF reports)
- [ ] Implement batch processing
- [ ] Add molecular docking capabilities
- [ ] Create mobile-responsive design improvements
- [ ] Add more visualization options
- [ ] Implement caching for faster responses

---

## 📊 Project Status

This project is actively maintained and under continuous development. Check the [Issues](https://github.com/pavankontham/MediMatch_AI/issues) page for current tasks and upcoming features.

---

<div align="center">

**Made with ❤️ for the drug discovery community**

⭐ Star this repo if you find it helpful!

</div>

