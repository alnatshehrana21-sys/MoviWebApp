# 🎬 MovieApp

MovieApp is a professional web application built with **Flask** and **SQLAlchemy ORM**. It allows users to manage personalized movie collections by fetching real-time data and posters from the **OMDb API**.

---

## 🚀 Features

* **User Management**: Create unique profiles to categorize movie collections.
* **OMDb API Integration**: Automatically fetches movie titles, directors, release years, and high-quality posters.
* **Smart Search**: Support for optional year filtering to find the exact movie version you want.
* **Full CRUD Functionality**: 
    * **Create**: Add new users and movies.
    * **Read**: View user-specific movie grids.
    * **Update**: Edit movie titles directly from the UI.
    * **Delete**: Remove movies with a single click.

---

## 🛠️ Project Structure

```text
MoviWebApp/
├── app.py                # Main Application Entry Point
├── data_manager/         # CRUD Logic Package
│   └── main.py           # DataManager Class Logic
├── models/               # Database Models Package
│   └── main.py           # SQLAlchemy User and Movie Models
├── templates/            # Jinja2 HTML Templates
│   ├── base.html         # Global Layout (Bootstrap 5)
│   ├── index.html        # User Dashboard
│
