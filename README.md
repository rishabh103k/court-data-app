# 🏛 Court-Data Fetcher & Mini-Dashboard

This is a web app built for my internship assessment. It fetches court case metadata using a known valid CNR number and displays the information in a user-friendly dashboard.

---

## 📌 Court Chosen

**Faridabad District Court** via [eCourts Portal](https://services.ecourts.gov.in/ecourtindia_v6/)

We used a working CNR number:  
**`HRFB020002082023`**  
(because scraping by case number requires JS form submissions and CAPTCHA handling)

---

## 🎯 Features

- Input Case Type, Number, and Year via a simple web form
- Scrapes:
  - Petitioner name
  - Respondent name
  - Status
  - Hearing date
  - Judgment/order PDF (sample link)
- Displays all data in a clean layout
- Logs queries in SQLite database

---

## 🛠 Tech Stack

- Python
- Flask
- HTML (Jinja2 Templates)
- BeautifulSoup4
- SQLite (for logging)

---

## 🧠 CAPTCHA Handling Strategy

The eCourts portal does use dynamic tokens and occasional CAPTCHA.  
To stay compliant and ensure timely submission:

- We used a known valid **CNR number** to bypass the form submission/CAPTCHA complexity
- Real scraping based on inputs can be added later using **Selenium** or **Playwright** for automation

---

## ⚙️ Setup Instructions

### 1. Clone the repo:

```bash
git clone https://github.com/your-username/court-data-app.git
cd court-data-app
