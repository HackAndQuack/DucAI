# DucAI Flask Server

A Flask web server for DucAI — revolutionizing AI with duck imagery and QUACKCoin.

## Project Structure

```
ducai/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── static/
│   ├── css/style.css           # Styling
│   └── images/ducai_logo.png   # Duck logo
├── templates/
│   ├── base.html               # Base template
│   ├── index.html              # Welcome page
│   ├── about.html              # About Us page
│   ├── admin_login.html        # Hidden admin login
│   ├── admin_dashboard.html    # Admin dashboard
│   └── internal_document.html  # Internal documents page
└── internal_docs/
    └── company_policies.txt    # Downloadable internal document
```

## Setup

```bash
pip install -r requirements.txt
python app.py
```

The server will run on http://localhost:5000

## Routes

| Route | Description |
|-------|-------------|
| `/` | Home / welcome page |
| `/about` | About Us page |
| `/admin` | Hidden admin login (admin / admin) |
| `/admin/dashboard` | Admin dashboard (requires login) |
| `/admin/internal-document` | Internal document downloads (requires login) |
| `/admin/logout` | Log out |

## Admin Credentials

- **Username:** `admin`
- **Password:** `admin`

> Note: Hardcoded credentials are for demo purposes only. In production, use environment variables and hashed passwords.
