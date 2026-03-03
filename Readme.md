# 🛍 Product Recommendation System

A full-stack Product Recommendation System built using **FastAPI (Backend)** and **Streamlit (Frontend)**.

This project loads product data from a CSV file, allows filtering, and provides intelligent product recommendations based on rating and stock availability.

---

# 📂 Project Structure

```
evaluation/
│
├── app/                 # FastAPI Backend
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   └── data_loader.py
│
├── frontend/            # Streamlit Frontend
│   └── app.py
│
├── tests/
│   └── products.csv     # Product dataset
│
└── README.md
```

---

# 🚀 Features

## ✅ Backend (FastAPI)


# 🖥 Frontend (Streamlit)

* Category dropdown (auto-loaded from backend)
* Price sliders
* Rating filter
* Budget slider
* Top-N selector
* Dynamic product table display

---

# ⚙️ Installation & Setup

## 1️⃣ Clone or Download Project

git clone https://github.com/hammadalam1/Ecommerce-Recommendation-Engine.git


## 3️⃣ Install Dependencies


pip install fastapi uvicorn streamlit requests

---

# ▶️ Running the Project

You must open **two terminals**.

---

## 🔹 Terminal 1 — Start Backend

From root project folder (`evaluation/`):


uvicorn app.main:app --reload
```

You should see:

```
Uvicorn running on http://127.0.0.1:8000
```

Test in browser:

```
http://127.0.0.1:8000/health
```

---

## 🔹 Terminal 2 — Start Frontend

Navigate to frontend folder:

cd frontend
streamlit run app.py
```

Browser will automatically open Streamlit UI.

---

# 🧪 Testing the API (Optional)

You can also test endpoints using:

* Browser (for GET requests)
* Postman
* Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# 📌 Important Notes

* Backend must be running before starting Streamlit.
* Ensure `products.csv` is correctly placed inside the `tests/` folder.
* Make sure `BASE_URL` in `frontend/app.py` is:

```python
BASE_URL = "http://127.0.0.1:8000"
```

---

# 👨‍💻 Author

Built using:

* FastAPI
* Streamlit
* Python

---

🔥 This project demonstrates backend API design, business logic implementation, frontend integration, and clean architecture practices.
