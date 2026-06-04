# 📚 Dokumentasi API MAPAN Data Science

**Base URL Data Science (Python):** `http://ds-mapan.thrqrhmn.my.id`


API ini tidak memerlukan token otorisasi (terbuka untuk Frontend).

### 1. GET DATA GRAFIK - Persebaran Gaji (GET)

Digunakan oleh halaman "Eksplorasi Gaji" untuk menampilkan grafik (Chart.js/Recharts) berdasarkan 32.000 data CSV.

* **Endpoint:** `/api/salary-distribution`
* **Method:** `GET`
* **Query Parameters (Opsional):** * `job_title` (Contoh: `Data Analyst`)
* `location` (Contoh: `Jakarta`)


* **Contoh Pemanggilan Lengkap:** `http://<ip-server>:8100/api/salary-distribution?job_title=Data&location=Jakarta`
* **Response Sukses (200 OK):**
```json
[
    {
        "job_title": "Data Analyst",
        "company_name": "PT ABC",
        "location": "Jakarta Selatan",
        "mean_salary": 8500000.0
    },
    {
        "job_title": "Data Engineer",
        "company_name": "PT XYZ",
        "location": "Jakarta Pusat",
        "mean_salary": 12000000.0
    }
]

```



### 2. ESTIMASI GAJI PINTAR - Prediksi Machine Learning (POST)

Digunakan untuk fitur kalkulator/prediksi gaji dengan menggunakan model *Random Forest* tim Data Science.

* **Endpoint:** `/api/predict-salary`
* **Method:** `POST`
* **Body Request (JSON):**
```json
{
    "job_title": "Frontend Developer",
    "location": "Jakarta Raya"
}

```


* **Response Sukses (200 OK):**
```json
{
    "estimated_salary": 9500000.0
}

```
