

# from open_browser import open_browser
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import json

# if __name__ == "__main__":
# 	driver = open_browser()
# 	url = "https://www.actuarylist.com"  # Update to your target page
# 	driver.get(url)

# 	jobs_data = []

# 	# Wait for the section to load
# 	try:
# 		section = WebDriverWait(driver, 20).until(
# 			EC.presence_of_element_located((By.CSS_SELECTOR, "section.section.Job_grid-section__kgIsR"))
# 		)
# 		job_cards = section.find_elements(By.CSS_SELECTOR, "div.Job_job-card__YgDAV")
# 		for card in job_cards:
# 			# Company name
# 			company_elem = card.find_element(By.CSS_SELECTOR, "p.Job_job-card__company__7T9qY")
# 			company = company_elem.text.strip() if company_elem else ""

# 			# Job title (position)
# 			position_elem = card.find_element(By.CSS_SELECTOR, "p.Job_job-card__position__ic1rc")
# 			position = position_elem.text.strip() if position_elem else ""

# 			# Country name (first country link)
# 			try:
# 				country_elem = card.find_element(By.CSS_SELECTOR, "a.Job_job-card__country__GRVhK")
# 				country = country_elem.text.strip()
# 			except Exception:
# 				country = ""

# 			# Job posting date
# 			try:
# 				posted_elem = card.find_element(By.CSS_SELECTOR, "p.Job_job-card__posted-on__NCZaJ")
# 				posted_on = posted_elem.text.strip()
# 			except Exception:
# 				posted_on = ""

# 			job_info = {
# 				"company": company,
# 				"job_title": position,
# 				"country": country,
# 				"posted_on": posted_on
# 			}
# 			jobs_data.append(job_info)
# 			print(f"Company: {company}\nJob Title: {position}\nCountry: {country}\nPosted: {posted_on}\n{'-'*40}")
# 		# Save to file
# 		with open("extracted_jobs.json", "w", encoding="utf-8") as f:
# 			json.dump(jobs_data, f, ensure_ascii=False, indent=2)
# 		print(f"Saved {len(jobs_data)} jobs to extracted_jobs.json")
# 	except Exception as e:
# 		print(f"Error: {e}")

# 	input("Press Enter to exit and close the browser...")
# 	driver.quit()
from open_browser import open_browser
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pymongo import MongoClient
import json

# MongoDB Connection
MONGO_URI = "mongodb://127.0.0.1:27017/jobdb"
client = MongoClient(MONGO_URI)
db = client["job_database"]  # database name
collection = db["jobs"]      # collection name

if __name__ == "__main__":
    driver = open_browser()
    url = "https://www.actuarylist.com"
    driver.get(url)

    jobs_data = []

    try:
        section = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "section.section.Job_grid-section__kgIsR"))
        )
        job_cards = section.find_elements(By.CSS_SELECTOR, "div.Job_job-card__YgDAV")

        for card in job_cards:
            company_elem = card.find_element(By.CSS_SELECTOR, "p.Job_job-card__company__7T9qY")
            company = company_elem.text.strip() if company_elem else ""

            position_elem = card.find_element(By.CSS_SELECTOR, "p.Job_job-card__position__ic1rc")
            position = position_elem.text.strip() if position_elem else ""

            try:
                country_elem = card.find_element(By.CSS_SELECTOR, "a.Job_job-card__country__GRVhK")
                country = country_elem.text.strip()
            except Exception:
                country = ""

            try:
                posted_elem = card.find_element(By.CSS_SELECTOR, "p.Job_job-card__posted-on__NCZaJ")
                posted_on = posted_elem.text.strip()
            except Exception:
                posted_on = ""

            job_info = {
                "company": company,
                "job_title": position,
                "country": country,
                "posted_on": posted_on
            }
            jobs_data.append(job_info)

            print(f"Company: {company}\nJob Title: {position}\nCountry: {country}\nPosted: {posted_on}\n{'-'*40}")

        # Save to JSON file
        with open("extracted_jobs.json", "w", encoding="utf-8") as f:
            json.dump(jobs_data, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(jobs_data)} jobs to extracted_jobs.json")

        # Save to MongoDB
        if jobs_data:
            collection.insert_many(jobs_data)
            print(f"Inserted {len(jobs_data)} jobs into MongoDB collection 'jobs'.")

    except Exception as e:
        print(f"Error: {e}")

    input("Press Enter to exit and close the browser...")
    driver.quit()
