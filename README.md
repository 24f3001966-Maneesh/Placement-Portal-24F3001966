# Placement-Portal-24F3001966

This **Placement Portal Application (PPA)** is a robust, decoupled web system designed to streamline campus recruitment for academic institutes. It facilitates seamless interaction between three core roles—**Admin (Institute)**, **Companies**, and **Students**—by replacing manual coordination with an automated, high-performance platform.

### Key Technical Architecture

The application is engineered for performance and scalability, adhering to modern full-stack development standards:

* 
**Backend**: Built with **Flask** as a high-performance RESTful API, utilizing **SQLAlchemy** for database interactions and **Flask-JWT-Extended** for secure, token-based authentication.


* 
**Frontend**: A responsive **VueJS** client-side application utilizing **Bootstrap 5** for a consistent and professional UI.


* 
**Asynchronous Processing**: Integrated with **Celery** and **Redis** to handle background tasks, including automated daily interview reminders, scheduled monthly placement reports, and user-triggered CSV exports.


* 
**Performance Optimization**: Implemented **Redis caching** to reduce latency for high-traffic data, such as approved placement drives and search queries.



This project serves as a comprehensive solution for managing the entire recruitment lifecycle—from initial company registration and drive approval to student application tracking, interview scheduling, and final placement analytics.