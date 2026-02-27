import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
import csv 
def scrape_facilities(output_filename="all_facilities.csv"):
    def get_department_urls(base_department_page):
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(base_department_page, headers=headers)
        if response.status_code != 200:
            print("Failed to load department page")
            return []
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find department links - usually anchor tags under some container
        # From the site structure, departments are linked in <a> inside divs with class 'department_list' or similar.
        # We'll look for all <a> tags under the departments section
        
        department_urls = []
        # Try to find all department links in the page - example selector:
        # You may need to inspect the actual page for correct container
        
        for a in soup.select('a[href^="/department/"]'):
            href = a.get('href')
            # Avoid duplicates & ensure valid dept urls that are not just the main page itself
            if href and href not in department_urls and href != '/department/':
                department_urls.append(href)
        
        return department_urls

    def scrape_facilities_from_departments(department_urls, output_filename="all_facilities.csv"):
        base_url = 'https://www.adishankara.ac.in'
        facility_names = []
        departments = []
        
        headers = {'User-Agent': 'Mozilla/5.0'}
        
        for dept_url in department_urls:
            full_url = urljoin(base_url, dept_url)
            response = requests.get(full_url, headers=headers)
            
            if response.status_code != 200:
                print(f"Failed to fetch page {full_url}, status code: {response.status_code}")
                continue
            
            soup = BeautifulSoup(response.text, 'html.parser')
            facilities_container = soup.find('div', id='facilitiesContent')
            
            if not facilities_container:
                print(f"Facilities section not found on {full_url}")
                continue
            
            facility_boxes = facilities_container.select('.laboratories_list .row > div')
            
            # Extract department name from URL
            dept_name = dept_url.strip('/').split('/')[-1].replace('-', ' ').title()
            
            for box in facility_boxes:
                name_tag = box.select_one('.info .name')
                name = name_tag.get_text(strip=True) if name_tag else None
                
                if name:
                    facility_names.append(name)
                    departments.append(dept_name)
        
        data = {
            'Facility Name': facility_names,
            'Department': departments
        }
        df = pd.DataFrame(data)
        df.to_csv(output_filename, index=False)
        print(f"All facilities saved to '{output_filename}' successfully.")

    # Main code:
    base_department_page = 'https://www.adishankara.ac.in'
    departments = get_department_urls(base_department_page)

    if departments:
        print(f"Found {len(departments)} departments.")
        scrape_facilities_from_departments(departments, output_filename)
    else:
        print("No departments found.")
