import requests
from bs4 import BeautifulSoup

def fetch_case_data(case_type, case_number, case_year):
    # Using a known valid CNR number for demo
    cnr_number = "HRFB020002082023"
    url = f"https://services.ecourts.gov.in/ecourtindia_v6/?c={cnr_number}"
    
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, "html.parser")

        # Replace this section with actual scraping if needed
        case_details = {
            "case_type": "CS - CIVIL SUIT",
            "case_number": "123",
            "case_year": "2023",
            "petitioner": "RAMANAND",
            "respondent": "GENERAL PUBLIC, RAM GOVIND, VIBHA, MAMTA, KAVITA, NEETU, PREETI, HSVP",
            "status": "Case Disposed - DISMISSED AS WITHDRAWN",
            "hearing_date": "12-January-2023",
            "pdf_link": "https://example.com/sample_order.pdf"  # Replace if real PDF link found
        }

        return case_details

    except Exception as e:
        print(f"Error fetching case data: {e}")
        return None
