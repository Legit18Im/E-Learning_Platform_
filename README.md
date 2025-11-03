# 🎓 E-Learning Platform (Django Project)

An interactive **E-Learning web application** built using **Python Django** that allows users to register, log in, explore available courses, and manage learning content in a simple and structured way.

This project was developed collaboratively as a **team of six members**, focusing on full-stack web development practices.  
Each member was responsible for a specific module — including backend, frontend, database, and design.

---

## 👥 Team Members & Roles

| Name | Role | Responsibilities |
|------|------|------------------|
| MD Hassan | **Team Lead** | Project planning, overall architecture, and version control |
| Member 2 | **Frontend Developer** | UI design, HTML/CSS templates, and responsive layout |
| Member 3 | **UI/UX Designer** | Interface design, color scheme, and visual consistency |
| **Jay Shahapurakar ** | **Backend Developer** | Django setup, models, authentication, and database management |
| Member 5 | **Database Engineer** | Schema design, migrations, and admin configuration |
| Member 6 | **Tester & Documentation** | QA testing, bug reporting, and README/document preparation |

---

## 🧰 Tech Stack Summary

| Category | Technologies Used |
|-----------|------------------|
| **Language** | Python 3.10 |
| **Framework** | Django 5.x |
| **Database** | SQLite (default for development) |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Tools** | VS Code, Git, Anaconda Environment |
| **Version Control** | GitHub |
| **Environment** | Windows 10 / 11 |
| **Design Tools** | Canva, Figma (for UI references) |

---

## 🚀 Project Overview

The E-Learning Platform enables users to:
- Register and log in securely using Django’s authentication system  
- Explore available courses fetched dynamically from the database  
- View instructor details and course descriptions  
- Access a responsive interface built with HTML and CSS  
- Navigate easily between Home, Courses, About, Contact, Login, and Signup pages  

The project follows the **Model-View-Template (MVT)** architecture of Django for clean separation of logic and presentation.

---


## 🧩 Project Workflow Diagram

[ User Interaction ]
↓
(Frontend Templates)
├── home.html
├── login.html
├── signup.html
↓
[ Views in Django ]

home_view() → Displays courses

signup_view() → Handles user registration

login_view() → Authenticates users

logout_view() → Logs out user
↓
[ Models Layer ]

Course model (title, description, price, instructor)

User model (built-in Django User)
↓
[ Database (SQLite) ]

Stores user & course data
↓
[ Response Back to Template ]

Renders dynamic HTML pages with context data



---

## ⚙️ Project Workflow

### 1. Environment Setup
- Configured Django within a virtual environment  
- Created the project `elearning_project`  
- Added modular apps: `courses` and `users`  
- Set up static and template directories  

### 2. Database & Models
- Created `Course` model in `courses/models.py`  
- Linked `Course` model with Django’s built-in `User` model using ForeignKey  
- Used SQLite as a lightweight database for development  

### 3. Views & Templates
- Developed views in `courses/views.py` and `users/views.py`  
- Templates:
  - `home.html` — list of available courses  
  - `courses.html` — course details page  
  - `login.html`, `signup.html` — authentication pages  
  - `about.html`, `contact.html` — informational pages  

### 4. Authentication System
- Used Django’s built-in authentication (`login`, `logout`, `authenticate`)  
- Implemented signup logic with custom validation and confirmation  
- Displayed dynamic navbar (Login/Logout) based on user authentication  

### 5. Front-End Design
- Created a modern UI using **HTML5 and CSS3**  
- Login and signup pages styled with separate CSS (`login.css`)  
- Implemented a responsive layout for better usability across devices  

---

## 🧰 Requirements

Before running the project, install all dependencies:

```bash
pip install django
pip install pillow


Set up your environment (if not done yet):

python -m venv venv
venv\Scripts\activate

Run the Project :

python manage.py runserver

Them Open This:

👉 http://127.0.0.1:8000/

```

🗂 Folder Structure

E-Learning Project Final Version/
│
├── elearning_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│
├── courses/
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── urls.py
│   ├── templates/
│       ├── home.html
│       ├── courses.html
│
├── users/
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│       ├── login.html
│       ├── signup.html
│
├── static/
│   ├── css/
│       ├── style.css
│       ├── login.css
│       ├── about.css
│       ├── contact.css
│
├── templates/
│   ├── about.html
│   ├── contact.html
│
├── db.sqlite3
└── manage.py


✨ Features Implemented

✅ User authentication (Login, Signup, Logout)
✅ Dynamic course listing from database
✅ Admin dashboard for course management
✅ Modern and responsive UI design
✅ Error messages for invalid input or login
✅ Role-based navbar display (Login ↔ Logout)
✅ Modular, well-structured Django app


🖼 Preview (Screenshots)


Homepage

![alt text](image.png)

Login Page

![alt text](image-1.png)

Signup Page

![alt text](image-2.png)

Courses

![alt text](image-3.png)


About

![alt text](image-4.png)

Contact

![alt text](image-5.png)


Admin Panel Login

![alt text](image-6.png)

Admin Panel 

![alt text](image-7.png)

Adding Courses

![alt text](image-8.png)




💡 Future Enhancements :

Features planned for future releases:

* 🎥 Integration of video lectures and downloadable PDFs

* 🔍 Course search and category filters

* 🧑‍🏫 Instructor dashboard for uploading courses

* 💳 Payment gateway (Razorpay / Stripe)

* ⭐ Ratings, reviews, and progress tracking

* 📱 Mobile-first responsive redesign

* 🔔 Notifications for course updates


🧑‍💻 Developer Notes

This project was developed collaboratively as part of a team learning initiative.
My primary responsibility as the Backend Developer included:

* Designing the database schema

* Writing Django models and views

* Implementing authentication logic

* Managing URL routing and admin configurations

Through this project, I gained strong hands-on experience in:

* Django MVT architecture

* Model relationships and database migrations

* Static and media file handling

* Backend debugging and testing


📈 Project Workflow Summary

| Step | Task              | Description                             |
| ---- | ----------------- | --------------------------------------- |
| 1    | Setup Environment | Configured Django & virtual environment |
| 2    | Create Models     | Defined Course model linked with User   |
| 3    | Develop Views     | Implemented backend logic               |
| 4    | Build Templates   | Designed frontend pages                 |
| 5    | Add Styling       | Applied CSS-based modern design         |
| 6    | Configure Auth    | Login, Signup, Logout system            |
| 7    | Final Testing     | Verified all modules and responsiveness |

----

🧾 Conclusion

This E-Learning Platform demonstrates the complete workflow of a Django-based web application, from backend logic and database management to front-end design and authentication.

It serves as a strong foundation for building a more advanced online learning platform in the future with interactive features and real-time learning analytics.

---

🌐 Run Locally

```
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


```

---
🏁 Final Thoughts

This project provided a real-world experience of working in a team-based Django web development environment.
It strengthened our collaboration, understanding of backend systems, and ability to connect frontend and backend effectively.

💬 Developed collaboratively by Team E-Learn with special focus on Backend Development by Jay Shahapurakar.

---
