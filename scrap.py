import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_scrap(output_filename="scraped_results.csv"):
    # List of URLs to scrape
    urls = [
        "https://www.adishankara.ac.in/",
        "https://www.adishankara.ac.in/about-us",
        "https://www.adishankara.ac.in/about-us#vision-and-mission",
        "https://www.adishankara.ac.in/about-us#history-and-milestone",
        "https://www.adishankara.ac.in/about/patron",
        "https://www.adishankara.ac.in/about/ceo-and-administrator",
        "https://www.adishankara.ac.in/about/governing-body",
        "https://www.adishankara.ac.in/about/adi-shankara-trust",
        "https://www.adishankara.ac.in/about/academic-council",
        "https://www.adishankara.ac.in/site/college-council",
        "https://www.adishankara.ac.in/about/managing-trustee",
        "https://www.adishankara.ac.in/about/associate-director",
        "https://www.adishankara.ac.in/about/principal",
        "https://www.adishankara.ac.in/about/cto",
        "https://www.adishankara.ac.in/about/deans",
        "https://www.adishankara.ac.in/about/head-of-the-departments",
        "https://www.adishankara.ac.in/about/legacy",
        "https://www.adishankara.ac.in/about/sister-institutions",
        "https://www.adishankara.ac.in/about/organogram",
        "https://www.adishankara.ac.in/about/statutory-committees",
        "https://www.adishankara.ac.in/department/all-faculty",
        "https://www.adishankara.ac.in/about/dignitaries-visited",
        "https://www.adishankara.ac.in/about/accreditations",
        "https://www.adishankara.ac.in/about/awards-and-accolades",
        "https://www.adishankara.ac.in/about/asiet",
        "https://www.adishankara.ac.in/about/mandatory-disclosure",
        "https://www.adishankara.ac.in/academic/aicte-ktu-approval-affiliation",
        "https://www.adishankara.ac.in/site/financial-statements",
        "https://www.adishankara.ac.in/site/ug-programs",
        "https://www.adishankara.ac.in/site/pg-programs",
        "https://www.adishankara.ac.in/site/phd-programs",
        "https://www.adishankara.ac.in/academic/curriculum-syllabus",
        "https://www.adishankara.ac.in/site/academic-calender",
        "https://www.adishankara.ac.in/ktu-circulars",
        "https://www.adishankara.ac.in/academic/international-relations",
        "https://www.adishankara.ac.in/academic/academic-handbook",
        "https://www.adishankara.ac.in/academic/internal-examination-committee",
        "https://www.adishankara.ac.in/academic/internal-examination-grievance-committee",
        "https://www.adishankara.ac.in/site/capacity-building-skill-enhancement",
        "https://www.adishankara.ac.in/department/civil-engineering",
        "https://www.adishankara.ac.in/department/computer-science-engineering",
        "https://www.adishankara.ac.in/department/artificial-intelligence-and-data-science",
        "https://www.adishankara.ac.in/department/computer-applications",
        "https://www.adishankara.ac.in/department/electronics-communication-engineering",
        "https://www.adishankara.ac.in/department/electrical-electronics-engineering",
        "https://www.adishankara.ac.in/department/electronics-and-biomedical-engineering",
        "https://www.adishankara.ac.in/department/mechanical-engineering",
        "https://www.adishankara.ac.in/department/robotics-and-automation",
        "https://www.adishankara.ac.in/department/business-school",
        "https://www.adishankara.ac.in/placement/about",
        "https://www.adishankara.ac.in/department/basic-science-humanities",
        "https://www.adishankara.ac.in/department/administration-department",
        "https://www.adishankara.ac.in/library/asiet-library",
        "https://www.adishankara.ac.in/campus/facilities/hostel",
        "https://www.adishankara.ac.in/campus/facilities/canteen",
        "https://www.adishankara.ac.in/campus/facilities/it-infrastructure",
        "https://www.adishankara.ac.in/campus/facilities/bank-atm",
        "https://www.adishankara.ac.in/campus/facilities/central-facilities",
        "https://www.adishankara.ac.in/campus/facilities/wellness-clinic-professional-counselling",
        "https://www.adishankara.ac.in/campus/facilities/transportation",
        "https://www.adishankara.ac.in/campus/facilities/fitness-and-wellbeing",
        "https://www.adishankara.ac.in/campus/facilities/power-backup",
        "https://www.adishankara.ac.in/campus/facilities/divyangjan-facilities",
        "https://www.adishankara.ac.in/campus/facility/anti-ragging-cell",
        "https://www.adishankara.ac.in/campus/facility/student-grievance-cell",
        "https://www.adishankara.ac.in/campus/facility/gender-equity-cell",
        "https://www.adishankara.ac.in/campus/facility/sc-st-committee",
        "https://www.adishankara.ac.in/campus/facility/women-empowerment-cell",
        "https://www.adishankara.ac.in/campus-internal-complaint-cell",
        "https://www.adishankara.ac.in/site/student-welfare",
        "https://www.adishankara.ac.in/campus/facility/scholarship",
        "https://www.adishankara.ac.in/library/asiet-library",
        "https://www.adishankara.ac.in/site/green-campus",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/ieee",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/arts-theatre-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/literary-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/institution-s-innovation-council-iic",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/quiz-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/uhv-cell",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/mathematics-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/science-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/faculty-professional-enrichment-cell",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/iei",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/asme",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/seem",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/entrepreneurship-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/isme",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/gdsc",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/saeindia",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/bmesi",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/ai-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/codex",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/ras",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/isa",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/trs",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/csi-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/photography-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/electoral-literacy-club",
        "https://www.adishankara.ac.in/campus/clubs-and-chapters/drone-club",
        "https://www.adishankara.ac.in/campus/parent-teacher-association",
        "https://www.adishankara.ac.in/campus/physical-education",
        "https://www.adishankara.ac.in/campus/staff-wellfare",
        "https://www.adishankara.ac.in/site/staff-grievance-committee",
        "https://www.adishankara.ac.in/campus/co-curricular",
        "https://www.adishankara.ac.in/campus/co-curricular-activities/brahma",
        "https://www.adishankara.ac.in/campus/co-curricular-activities/tech-fest-ashwamedha",
        "https://www.adishankara.ac.in/campus/co-curricular-activities/young-scientists-award",
        "https://www.adishankara.ac.in/campus/co-curricular-activities/cultural-fest",
        "https://www.adishankara.ac.in/campus/co-curricular-activities/sports",
        "https://www.adishankara.ac.in/iqac",
        "https://www.adishankara.ac.in/placement/about",
        "https://www.adishankara.ac.in/admission/programs-offered/b-tech-admissions",
        "https://www.adishankara.ac.in/admission/eligibility/b-tech-admissions",
        "https://www.adishankara.ac.in/admission/nri-quota/b-tech-admissions",
        "https://www.adishankara.ac.in/admission/fee-structure/b-tech-admissions",
        "https://www.adishankara.ac.in/admission/important-dates/b-tech-admissions",
        "https://www.adishankara.ac.in/admission/contact-us/b-tech-admissions",
        "https://www.adishankara.ac.in/admission/programs-offered/m-tech-admissions",
        "https://www.adishankara.ac.in/admission/eligibility/m-tech-admissions",
        "https://www.adishankara.ac.in/admission/fee-structure/m-tech-admissions",
        "https://www.adishankara.ac.in/admission/important-dates/m-tech-admissions",
        "https://www.adishankara.ac.in/admission/contact-us/m-tech-admissions",
        "https://www.adishankara.ac.in/admission/programs-offered/business-school-admissions",
        "https://www.adishankara.ac.in/admission/eligibility/business-school-admissions",
        "https://www.adishankara.ac.in/admission/fee-structure/business-school-admissions",
        "https://www.adishankara.ac.in/admission/important-dates/business-school-admissions",
        "https://www.adishankara.ac.in/admission/contact-us/business-school-admissions",
        "https://www.adishankara.ac.in/admission/programs-offered/computer-application",
        "https://www.adishankara.ac.in/admission/eligibility/computer-application",
        "https://www.adishankara.ac.in/admission/fee-structure/computer-application",
        "https://www.adishankara.ac.in/admission/important-dates/computer-application",
        "https://www.adishankara.ac.in/admission/contact-us/computer-application",
        "https://www.adishankara.ac.in/admission/boys-hostel-admissions",
        "https://www.adishankara.ac.in/admission/girls-hostel-admissions",
        "https://www.adishankara.ac.in/research/research-asiet",
        "https://www.adishankara.ac.in/research/research-guides",
        "https://www.adishankara.ac.in/research/faculty-with-phd",
        "https://www.adishankara.ac.in/research/research-scholar-asiet",
        "https://www.adishankara.ac.in/site/research-advisory-council",
        "https://www.adishankara.ac.in/site/fdps",
        "https://www.adishankara.ac.in/site/funded-projects",
        "https://www.adishankara.ac.in/site/consultancy",
        "https://www.adishankara.ac.in/site/patents",
        "https://www.adishankara.ac.in/research/industry-supported-labs",
        "https://www.adishankara.ac.in/site/mous",
        "https://www.adishankara.ac.in/site/publications",
        "https://www.adishankara.ac.in/innovation/iedc",
        "https://www.adishankara.ac.in/innovation/tbi",
        "https://www.adishankara.ac.in/innovation/ipr-cell",
        "https://www.adishankara.ac.in/innovation/iic",
        "https://www.adishankara.ac.in/innovation/fablab",
        "https://www.adishankara.ac.in/innovation/center-for-ai-iot-innovation",
        "https://www.adishankara.ac.in/innovation/nisp",
        "https://www.adishankara.ac.in/innovation/ariia",
        "https://www.adishankara.ac.in/campus-iipc",
        "https://www.adishankara.ac.in/site/nep",
        "https://www.adishankara.ac.in/campus/nss-asiet",
        "https://www.adishankara.ac.in/site/awards",
        "https://www.adishankara.ac.in/site/bhoomithra-sena",
        "https://www.adishankara.ac.in/site/unnat-bharat-abhiyan",
        "https://www.adishankara.ac.in/site/swachh-bharat",
        "https://www.adishankara.ac.in/site/urja-kiran",
        "https://www.adishankara.ac.in/site/vidyuth",
        "https://www.adishankara.ac.in/site/red-ribbon-club",
        "https://www.adishankara.ac.in/site/punarjjani",
        "https://www.adishankara.ac.in/site/home-homeless",
        "https://www.adishankara.ac.in/site/paaristhithikam",
        "https://www.adishankara.ac.in/site/response-to-covid",
        "https://www.adishankara.ac.in/site/flood-relief",
        "https://www.adishankara.ac.in/site/laarc",
        "https://www.adishankara.ac.in/site/river-rejuvenation",
        "https://www.adishankara.ac.in/site/mappathon",
        "https://www.adishankara.ac.in/site/project",
        "https://www.adishankara.ac.in/site/tourism-club-kerala",
        "https://www.adishankara.ac.in/site/standards-clubs",
        "https://www.adishankara.ac.in/site/bhumi",
        "https://www.adishankara.ac.in/site/asaad",
        "https://www.adishankara.ac.in/gallery"
    ]

    def scrape_page(url):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove unnecessary elements
            for element in soup(['script', 'style', 'header', 'footer', 'nav']):
                element.decompose()
            
            # Get clean text
            text = soup.get_text(separator='\n', strip=True)
            return text[:15000]  # Truncate if needed
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            return None

    # Main scraping process
    results = []

    for url in urls:
        print(f"Processing: {url}")
        
        page_text = scrape_page(url)
        if not page_text:
            continue
        
        results.append({
            'url': url,
            'raw_text': page_text
        })


    # Save results
    df = pd.DataFrame(results)
    df.to_csv(output_filename, index=False)
    print(f"Scraping completed. Results saved to {output_filename}")

# Run the function
if __name__ == "__main__":
    scrape_scrap()
