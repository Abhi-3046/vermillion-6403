# Vermillion Gallery

**Art & Poetry That Speaks Before You Ask**

A dual-section web application that reimagines the digital experience of art and poetry, featuring a curated gallery, poetry showcase, and serendipitous discovery mode.

## Project Structure

```
.
├── app/                    # Flask application
│   ├── templates/          # HTML templates
│   ├── static/             # CSS, JavaScript, and static assets
│   └── __init__.py
│
├── assets/                 # Media content
│   └── images/
│       ├── artwork/        # Gallery artworks
│       ├── artists/        # Artist images
│       └── poetry/         # Poetry-related media
│
├── config/                 # Configuration files
│   ├── settings.py         # Main configuration
│   ├── .env.example        # Environment variables template
│   └── .env                # Environment variables (not in git)
│
├── database/               # Database scripts
│   ├── schema.sql          # Database schema
│   ├── seed.sql            # Sample data
│   └── setup_db.py         # Database initialization
│
├── docs/                   # Documentation
│   ├── DESIGN.md           # Design system
│   └── Vermillion_Gallery_PRD.md  # Product requirements
│
├── public/                 # Public-facing HTML and assets
│   ├── code.html
│   ├── static_preview.html
│   └── screen.png
│
├── app.py                  # Application entry point
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup

### Prerequisites
- Python 3.8+
- MySQL 5.7+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd vermillion_gallery
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp config/.env.example config/.env
   # Edit config/.env with your database credentials
   ```

5. **Initialize database**
   ```bash
   python database/setup_db.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

The application will be available at `http://localhost:5000`

## Features

- **Gallery** — Curated art collection with mood-based tagging
- **Poetry** — Literary works with cross-medium pairing
- **Wander** — Serendipitous discovery mode for organic exploration
- **Analytics** — Engagement tracking (views, likes, time spent)
- **Admin Dashboard** — Content curation and insights

## Design System

See [DESIGN.md](docs/DESIGN.md) for the complete design system including colors, typography, and spacing guidelines.

## Documentation

- [Product Requirements Document](docs/Vermillion_Gallery_PRD.md)
- [Design System](docs/DESIGN.md)

## License

Confidential | v1.0 | May 2025
