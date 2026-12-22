# 🥗 HealthyBite

### Eat Better. Live Healthier.

**HealthyBite** is a web-based healthy food platform focused on providing good-quality, fresh, hygienic and nutritious food. It makes discovering meals, exploring food options and ordering food a convenient experience.

🌐 **Live Website:** [Visit HealthyBite](https://healthy-bite-alpha.vercel.app/)

📂 **GitHub Repository:** [Megesh001000/Healthy-Bite](https://github.com/Megesh001000/Healthy-Bite)

---

## 🌿 Our Mission

We believe that good food is an important part of a healthy lifestyle.

HealthyBite aims to make healthy eating more accessible by bringing food discovery and online ordering together in one convenient platform.

Our focus is on quality, freshness, hygiene and a better food experience.

## ✨ Features

### 🍽️ Food Discovery
- Browse available food items.
- Explore food categories.
- Search for food items.
- View individual food details.
- Explore nutritional information.

### 👤 User Authentication
- Customer registration.
- Secure username and password login.
- OTP-based login.
- Password visibility toggle.
- Forgot password functionality.
- Password validation.

### 🛒 Food Ordering
- Browse food items and their prices.
- Access individual food details.
- Login before placing orders.
- Order and payment-related functionality.

### ⚙️ Administration
- Django administration panel.
- Manage food items and categories.
- Update food descriptions and prices.
- Manage food availability.
- Manage customer and order information.

---

## 📸 Application Screenshots

### 🏠 Homepage

The landing page introduces HealthyBite and provides direct access to the food menu.

![HealthyBite Homepage](screenshots/homepage.png)

### 🍴 Food Menu

Browse available meals, explore food categories and search for food items.

![HealthyBite Menu](screenshots/menu.png)

### 🥘 Food Details

View food descriptions, nutritional information and pricing before ordering.

![HealthyBite Food Details](screenshots/food-detail.png)

### 📝 Customer Registration

Create an account to access the food ordering experience.

![HealthyBite Registration](screenshots/registration.png)

### 🔐 Customer Login

Access the platform using password-based or OTP-based authentication.

![HealthyBite Login](screenshots/login.png)

### ℹ️ About HealthyBite

Learn about the platform's focus on fresh food, convenient ordering and a secure customer experience.

![HealthyBite About](screenshots/about.png)

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Django |
| Frontend | HTML5, CSS3, JavaScript |
| UI Framework | Bootstrap |
| Database | MySQL / TiDB Cloud |
| Database Integration | Django ORM, django-tidb, PyMySQL |
| Image Processing | Pillow |
| Environment Configuration | python-dotenv |
| Deployment | Vercel |
| Cloud Database Hosting | TiDB Cloud |

---

## 🏗️ Application Architecture

HealthyBite uses Django as its backend framework and Django ORM for database operations.

```text
                 Customer
                    |
                    v
              Web Interface
                    |
                    v
              Django Backend
                    |
          +---------+---------+
          |         |         |
          v         v         v
        Core     Accounts    Food
          |         |         |
          +---------+---------+
                    |
                    v
                Django ORM
                    |
                    v
               TiDB Cloud
                    |
                    v
              MySQL Database
```

---

## ☁️ Deployment

HealthyBite is deployed using cloud infrastructure.

| Service | Platform |
|---|---|
| Web Application | Vercel |
| Cloud Database | TiDB Cloud |
| Framework | Django |

The production application connects to TiDB Cloud through the Django TiDB database backend.

The application uses separate database configurations for local development and production deployment.

---

## 💻 Run Locally

### Prerequisites

Make sure you have the following installed:

- Python
- MySQL Server 8.4 or later for local MySQL development
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/Megesh001000/Healthy-Bite.git
cd Healthy-Bite/healthybite
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the Django project directory.

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=healthybite
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=3306
```

Replace the database credentials with your own local MySQL credentials.

**Important:** Never commit your `.env` file or expose database credentials in public repositories.

### 5. Create the database

Open MySQL and execute:

```sql
CREATE DATABASE healthybite;
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

Django administration:

```text
http://127.0.0.1:8000/admin/
```

---

## 📁 Project Structure

```text
Healthy-Bite/
│
├── healthybite/
│   ├── accounts/             # User authentication
│   ├── core/                 # Core application functionality
│   ├── food/                 # Food, categories and orders
│   ├── healthybite/          # Django project settings
│   ├── templates/            # HTML templates
│   ├── static/               # CSS, JavaScript and images
│   ├── manage.py
│   └── requirements.txt
│
├── screenshots/              # Application screenshots
├── .gitignore
└── README.md
```

---

## 🔮 Future Enhancements

- Persistent cloud storage for uploaded food images.
- Improved nutritional information presentation.
- Expanded healthy food categories.
- Enhanced customer ordering experience.
- Improved mobile responsiveness.
- Additional performance and security enhancements.

---

## 🎯 Our Vision

HealthyBite is built around a simple idea:

**Healthy food should be good-quality, delicious and accessible.**

We aim to make choosing better food a convenient and enjoyable part of everyday life.

---

## 👨‍💻 Developer
<p><strong>Megeshwaran M</strong><br>
<a href="https://megeshwaranmportfolio.vercel.app">Portfolio<a><br>
GitHub: <a href="https://github.com/Megesh001000">@Megesh001000</a></p>

<p><strong>Dharshan M</strong><br>
GitHub: <a href="https://github.com/Dharshandharshan">@Dharshandharshan</a></p>

<p align="center">
  🥗 <b>HealthyBite — Eat Better. Live Healthier.</b>
</p>