import requests
from bs4 import BeautifulSoup
import pandas as pd
import csv

def scrape_faculty(output_filename="faculty_data.csv"):
    # Initialize lists for combined data


    base_url = "https://www.adishankara.ac.in"
    departments_list_url = base_url + "/departments"
    deans_url = base_url + "/about/deans"
    ceo_admin_url = base_url + "/about/ceo-and-administrator"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }


    def get_department_links():
        print(f"Fetching departments from: {departments_list_url}")
        res = requests.get(departments_list_url, headers=headers)
        soup = BeautifulSoup(res.text, "html.parser")

        department_links = []
        for a in soup.select("a[href^='/department/']"):
            text = a.get_text(strip=True)
            href = a.get("href")
            full_url = base_url + href
            department_links.append((text, full_url))

        return list(set(department_links))  # remove duplicates


    def get_faculty_from_department(dept_name, dept_url):
        print(f"Scraping faculty in: {dept_name} -> {dept_url}")
        res = requests.get(dept_url, headers=headers)
        soup = BeautifulSoup(res.text, "html.parser")

        people = []
        for box in soup.select("#peopleContent .faculty_list .box"):
            name = box.select_one(".name").text.strip()
            position = box.select_one(".position").text.strip()
            profile_href = box.get("href", "")
            profile_url = base_url + profile_href if profile_href.startswith("/") else profile_href

            img_tag = box.select_one("img")
            img_src = img_tag["src"] if img_tag else ""
            img_url = base_url + img_src if img_src.startswith("/") else img_src

            people.append({
                
                "Department": dept_name,
                "Name": name,
                "Position": position,
                "Profile URL": profile_url,
                
            })

        return people


    def get_deans():
        print(f"Scraping deans from: {deans_url}")
        res = requests.get(deans_url, headers=headers)
        soup = BeautifulSoup(res.text, "html.parser")

        deans = []
        for box in soup.select(".certification_box"):
            name = box.select_one(".certi_name").text.strip()
            position = box.select_one(".info").text.strip()

            img_tag = box.select_one("img")
            img_src = img_tag["src"] if img_tag else ""
            img_url = base_url + img_src if img_src.startswith("/") else img_src

            deans.append({
                
                "Department": "",
                "Name": name,
                "Position": position,
                "Profile URL": "",
                
            })

        return deans


    def get_ceo_and_admin():
        print(f"Scraping CEO & Administrator from: {ceo_admin_url}")
        res = requests.get(ceo_admin_url, headers=headers)
        soup = BeautifulSoup(res.text, "html.parser")

        name_box = soup.select_one(".hilight p")
        name = name_box.text.strip().replace('Guru Seva Nirata', '').strip().strip('"')

        img_tag = soup.select_one(".img_box img")
        img_src = img_tag["src"] if img_tag else ""
        img_url = base_url + img_src if img_src.startswith("/") else img_src

        return [{
            
            "Department": "",
            "Name": name,
            "Position": "CEO & Administrator",
            "Profile URL": ceo_admin_url
            
        }]


    def get_associate_director():
        url = "https://www.adishankara.ac.in/about/associate-director"
        print(f"Scraping Associate Director from: {url}")
        res = requests.get(url, headers=headers)
        soup = BeautifulSoup(res.text, "html.parser")

        img_tag = soup.select_one(".img_box img")
        img_src = img_tag["src"] if img_tag else ""
        img_url = base_url + img_src if img_src.startswith("/") else img_src

        content_area = soup.select_one(".lft_sec")
        strong_tags = content_area.find_all("strong")
        name = strong_tags[-2].text.strip() if len(strong_tags) >= 2 else ""

        position = "Senior Associate Director"

        return [{
            
            "Department": "",
            "Name": name,
            "Position": position,
            "Profile URL": url,
            
        }]


    def save_to_csv(data):
        print(f"Saving to {output_filename}...")
        with open(output_filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=[ "Department", "Name", "Position", "Profile URL"])
            writer.writeheader()
            writer.writerows(data)
        print("✅ Done. Data saved to:", output_filename)


    
    all_data = []

    departments = get_department_links()
    for dept_name, dept_url in departments:
        people = get_faculty_from_department(dept_name, dept_url)
        all_data.extend(people)

    all_data.extend(get_deans())
    all_data.extend(get_ceo_and_admin())
    all_data.extend(get_associate_director())

    save_to_csv(all_data)


