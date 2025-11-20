🎓 E-Learning Platform - Full Stack Django Application

Welcome to the E-Learning Platform, a comprehensive multi-vendor Learning Management System (LMS) that I developed using Django.

This project isn't just a simple website; it's a fully functional marketplace where instructors can sell courses, students can learn and earn rewards, and administrators can manage the ecosystem with a revenue model.

🚀 Project Overview & Vision

My goal was to build a platform that mimics real-world giants like Udemy or Coursera but with my own custom logic. I wanted to focus on user engagement (gamification), business logic (commissions), and smart content delivery (recommendations).

🔑 Key Highlights:

Role-Based System: Distinct workflows for Students, Instructors, and Admins.

Gamification: A custom badge system that rewards students upon course completion.

Smart Recommendations: A logic-based engine (Collaborative Filtering & Trending) to suggest courses.

Monetization: An approval system where the platform takes a 30% cut of instructor revenue.

Interactivity: Integrated Chatbot and Review system.

🛠️ Tech Stack

Backend: Python, Django 5.x

Frontend: HTML5, CSS3, JavaScript (Custom scripts for Chatbot & UI)

Database: SQLite (Development)

Media Handling: Pillow (for Profile Pics & Thumbnails)

Version Control: Git & GitHub

🌟 Features & Work Done

1. Student Module (The Learning Experience)

Authentication: Secure Signup/Login with role selection.

Course Discovery: * Search bar by title/description.

Filter by category (Web Dev, Data Science, etc.).

Sorting (Price Low/High).

Smart Homepage:

Trending Courses: Automatically identifies top-selling courses.

Recommended For You: Suggests courses based on what similar users are buying (Collaborative Filtering logic).

Cart & Checkout: Full "Add to Cart" -> "Checkout" -> "Enrollment" flow.

Learning Environment:

Video player with a sidebar navigation for Sections & Lessons.

Progress Tracking: "Mark as Complete" button updates progress bars (0-100%).

Gamification:

Badges: System automatically awards badges (Novice, Apprentice, Master) when a course is finished.

Badge Gallery: A dedicated profile section to showcase earned achievements.

Engagement: Students can leave star ratings and reviews for courses they own.

2. Instructor Module (The Content Creators)

Instructor Dashboard: A private hub to manage content.

Course Management: Create, Edit, and Delete courses.

Content Organization: Add Sections (Modules) and Lessons (Videos) via a structured interface.

Analytics:

Real-time tracking of Total Students and Total Courses.

Revenue Calculator: Shows total earnings and per-course revenue generation.

3. Admin/Platform Module (The Business Logic)

Course Approval System: New courses uploaded by instructors are hidden (Pending) by default.

Quality Control: Admin reviews the course and marks it as "Published" to make it live.

Revenue Model: The admin panel calculates and displays a 30% Platform Fee for every course listed, simulating a real business model.

4. Additional Features

Chatbot: A JavaScript-powered rule-based chatbot to answer FAQs (Pricing, Passwords, etc.).

Responsive UI: Parallax scrolling hero section and responsive grid layouts for mobile compatibility.

⚙️ Installation & Setup

If you want to run this project locally on your machine, follow these steps:

1. Clone the Repository

git clone [https://github.com/YourUsername/E-Learning_Platform.git](https://github.com/YourUsername/E-Learning_Platform.git)
cd E-Learning_Platform


2. Create a Virtual Environment

python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate


3. Install Dependencies

pip install django pillow


4. Database Setup

python manage.py makemigrations
python manage.py migrate


5. Create Superuser (Admin)

python manage.py createsuperuser


6. Run the Server

python manage.py runserver
`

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



---
