#!/usr/bin/env python3
"""
Space Engineers 2 Wiki Ore Scraper
Scrapes ore names and masses from spaceengineers2.wiki.gg using Selenium
version 0.1.0

EDUCATIONAL USE ONLY: This scraper demonstrates web scraping concepts
and robots.txt compliance. Always respect website policies.
"""

import sys
import csv
import re
import time
import random
import undetected_chromedriver as uc
import selenium_stealth as stealth
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://spaceengineers2.wiki.gg"
USER_AGENT = "EducationalBot/0.1.0 (Learning Web Scraping; +https://github.com/yourusername/Selenium-Training)"

def error_logging_to_file(error_message):
    """Log errors to a file."""
    # Get current date and time
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    current_date = time.strftime("%Y-%m-%d", time.localtime())
    
    with open(f"logs/scraper_errors-{current_date}.log", "a", encoding="utf-8") as error_file:
        error_file.write(f"{current_time} - ERROR: {error_message}\n")


def log_robots_compliance(message):
    """Log robots.txt compliance checks."""
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    current_date = time.strftime("%Y-%m-%d", time.localtime())
    
    with open(f"logs/robots_compliance-{current_date}.log", "a", encoding="utf-8") as log_file:
        log_file.write(f"{current_time} - {message}\n")


def check_robots_txt(base_url, user_agent="*"):
    """
    Check if scraping is allowed by robots.txt.
    
    This function demonstrates ethical web scraping by checking the website's
    robots.txt file before attempting to scrape. This is a best practice that
    all web scrapers should follow.
    
    Args:
        base_url: The base URL of the website (e.g., "https://example.com")
        user_agent: User agent to check (default: "*" for all bots)
    
    Returns:
        RobotFileParser object for further checks, or None if robots.txt couldn't be read
    """
    robots_url = urljoin(base_url, "/robots.txt")
    rp = RobotFileParser()
    rp.set_url(robots_url)
    
    print(f"Checking robots.txt at: {robots_url}")
    log_robots_compliance(f"Checking robots.txt at: {robots_url}")
    
    try:
        rp.read()
        print(f"✓ Successfully read robots.txt")
        log_robots_compliance(f"Successfully read robots.txt from {robots_url}")
        return rp
    except Exception as e:
        print(f"⚠ Warning: Could not read robots.txt: {e}")
        print("  This might mean the site has no robots.txt file.")
        log_robots_compliance(f"Warning: Could not read robots.txt: {e}")
        return None


def get_crawl_delay(rp, user_agent="*"):
    """
    Get the crawl delay specified in robots.txt.
    
    The crawl-delay directive tells scrapers how long to wait between requests.
    Respecting this is important for ethical scraping.
    
    Args:
        rp: RobotFileParser object (from check_robots_txt)
        user_agent: User agent to check
    
    Returns:
        Crawl delay in seconds (float), or None if not specified
    """
    if rp is None:
        return None
    
    try:
        # Try to get crawl delay for specific user agent
        delay = rp.crawl_delay(user_agent)
        if delay is not None:
            log_robots_compliance(f"Crawl-delay for '{user_agent}': {delay} seconds")
            return float(delay)
        
        # Try to get crawl delay for all bots (*)
        delay = rp.crawl_delay("*")
        if delay is not None:
            log_robots_compliance(f"Crawl-delay for '*': {delay} seconds")
            return float(delay)
        
        log_robots_compliance("No crawl-delay specified in robots.txt")
        return None
    except Exception as e:
        log_robots_compliance(f"Error reading crawl-delay: {e}")
        return None


def get_request_rate(rp, user_agent="*"):
    """
    Get the request rate specified in robots.txt.
    
    The request-rate directive specifies how many requests can be made
    in a given time period (e.g., "1/10s" means 1 request per 10 seconds).
    
    Args:
        rp: RobotFileParser object (from check_robots_txt)
        user_agent: User agent to check
    
    Returns:
        Tuple of (requests, seconds) or None if not specified
    """
    if rp is None:
        return None
    
    try:
        # Try to get request rate for specific user agent
        rate = rp.request_rate(user_agent)
        if rate is not None:
            log_robots_compliance(f"Request-rate for '{user_agent}': {rate.requests} requests per {rate.seconds} seconds")
            return (rate.requests, rate.seconds)
        
        # Try to get request rate for all bots (*)
        rate = rp.request_rate("*")
        if rate is not None:
            log_robots_compliance(f"Request-rate for '*': {rate.requests} requests per {rate.seconds} seconds")
            return (rate.requests, rate.seconds)
        
        log_robots_compliance("No request-rate specified in robots.txt")
        return None
    except Exception as e:
        log_robots_compliance(f"Error reading request-rate: {e}")
        return None


def calculate_delay(crawl_delay, request_rate, default_min=2.0, default_max=10.0):
    """
    Calculate the appropriate delay between requests based on robots.txt directives.
    
    Priority:
    1. crawl-delay (if specified)
    2. request-rate (if specified)
    3. default random delay (respects minimum if crawl-delay exists for other bots)
    
    Args:
        crawl_delay: Crawl delay from robots.txt (seconds)
        request_rate: Request rate from robots.txt (requests, seconds)
        default_min: Default minimum delay (seconds)
        default_max: Default maximum delay (seconds)
    
    Returns:
        Delay in seconds (float)
    """
    # Priority 1: Use crawl-delay if specified for our user agent or *
    if crawl_delay is not None:
        log_robots_compliance(f"Using crawl-delay: {crawl_delay} seconds")
        return crawl_delay
    
    # Priority 2: Calculate delay from request-rate
    if request_rate is not None:
        requests, seconds = request_rate
        delay = seconds / requests
        log_robots_compliance(f"Calculated delay from request-rate: {delay} seconds")
        return delay
    
    # Priority 3: Use default random delay
    # Note: Our default minimum (2 seconds) is already more polite than
    # most crawl-delay directives (typically 1 second)
    delay = random.uniform(default_min, default_max)
    log_robots_compliance(f"Using default random delay: {delay:.1f} seconds (more polite than typical 1s crawl-delay)")
    return delay


def check_url_allowed(rp, url, user_agent="*"):
    """
    Check if a specific URL is allowed to be scraped.
    
    Args:
        rp: RobotFileParser object (from check_robots_txt)
        url: The URL to check
        user_agent: User agent to check against
    
    Returns:
        True if allowed, False if disallowed, True if no robots.txt
    """
    if rp is None:
        # No robots.txt found, proceed with caution
        log_robots_compliance(f"No robots.txt - proceeding with caution for: {url}")
        return True
    
    allowed = rp.can_fetch(user_agent, url)
    
    if allowed:
        log_robots_compliance(f"✓ Allowed: {url}")
    else:
        log_robots_compliance(f"✗ Disallowed: {url}")
    
    return allowed

def setup_driver():
    """
    Set up undetected Chrome driver with stealth mode.
    
    Returns:
        Configured Chrome WebDriver instance
    """
    # Headless Chrome setup
    opts = uc.ChromeOptions()
    opts.headless = True
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    
    # Set a proper user agent that identifies this as an educational bot
    opts.add_argument(f"user-agent={USER_AGENT}")
    
    driver = uc.Chrome(options=opts, use_subprocess=False)
    
    # Use selenium-stealth to make the browser less detectable
    stealth.stealth(driver,
                    languages=["en-US", "en"],
                    vendor="Google Inc.",
                    platform="Win32",
                    webgl_vendor="Intel Inc.",
                    webgl_renderer="Intel Iris OpenGL Engine",
                    use_webdriver=True
                    )
    return driver

def get_ore_mass(oretype):
    """Get the mass of an ore from the wiki page."""
    driver = setup_driver()
    # construct ore page URL
    ore_page = urljoin(BASE_URL, f"/wiki/{oretype}")
    # navigate to ore page
    driver.get(ore_page)
    
    
    # Wait for the mass element to be present
    try: 
        element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME,"druid-row-mass"))
        )
    except Exception as e:
        error_logging_to_file(e)
        driver.quit()
        exit(1)
    # find mass element
    mass_element = driver.find_element(By.CLASS_NAME, "druid-data-mass")
    
    # extract mass text
    mass_text = mass_element.text.strip()
    # clean mass text
    mass_clean = re.sub(r'[^\d.]', '', mass_text)
    # convert mass to float
    mass_float = float(mass_clean)
    driver.quit()
    return mass_float
   

def main():
    """Main function to run the scraper."""
    print("=" * 60)
    print("Space Engineers 2 Wiki Ore Scraper")
    print("Educational Project - Demonstrating Ethical Web Scraping")
    print("=" * 60)
    print(f"\nTarget website: {BASE_URL}")
    print(f"User agent: {USER_AGENT}\n")
    
    # Step 1: Check robots.txt compliance
    print("Step 1: Checking robots.txt compliance...")
    print("-" * 60)
    rp = check_robots_txt(BASE_URL)
    
    # Initialize delay settings
    crawl_delay = None
    request_rate = None
    
    if rp:
        # Test a sample URL to see if scraping is allowed
        test_url = urljoin(BASE_URL, "/wiki/Iron")
        
        if check_url_allowed(rp, test_url):
            print("✓ Scraping is ALLOWED by robots.txt")
            
            # Check for crawl-delay directive
            crawl_delay = get_crawl_delay(rp, "*")
            if crawl_delay:
                print(f"✓ Crawl-delay specified: {crawl_delay} seconds")
            else:
                print("  No crawl-delay specified for our bot")
            
            # Check for request-rate directive
            request_rate = get_request_rate(rp, "*")
            if request_rate:
                requests, seconds = request_rate
                print(f"✓ Request-rate specified: {requests} request(s) per {seconds} seconds")
                calculated_delay = seconds / requests
                print(f"  (Equivalent to {calculated_delay:.1f} seconds between requests)")
            else:
                print("  No request-rate specified")
            
            # Determine which delay to use
            if crawl_delay or request_rate:
                print("\n✓ Will respect robots.txt timing directives")
            else:
                print("\n  No timing directives for our bot")
                print("  Using default polite delays (2-10 seconds)")
                print("  Note: This is MORE respectful than typical 1s crawl-delay")
            
            print("  Proceeding with scraping...\n")
        else:
            print("✗ Scraping is DISALLOWED by robots.txt")
            print("  Respecting website policies and exiting.")
            print("\n" + "=" * 60)
            print("Educational Note:")
            print("This scraper respects robots.txt directives.")
            print("Always check and respect website policies before scraping.")
            print("=" * 60)
            log_robots_compliance("Scraping disallowed by robots.txt - exiting")
            sys.exit(0)
    else:
        print("⚠ No robots.txt found - proceeding with caution")
        print("  Note: Absence of robots.txt doesn't mean scraping is allowed.")
        print("  Always check website terms of service.")
        print("  Using default polite delays (2-10 seconds)\n")
    
    # Step 2: Scrape ore data
    print("Step 2: Scraping ore data...")
    print("-" * 60)
    
    ore_type_list = ["Iron", "Copper"]
    ore_mass_dict = {}
    
    for i, ore_type in enumerate(ore_type_list):
        try:
            print(f"Fetching data for: {ore_type}")
            mass = get_ore_mass(ore_type)
            ore_mass_dict[ore_type] = mass
            print(f"  ✓ {ore_type}: {mass} kg")
            
            # Don't delay after the last request
            if i < len(ore_type_list) - 1:
                # Calculate appropriate delay based on robots.txt
                delay = calculate_delay(crawl_delay, request_rate)
                print(f"  Waiting {delay:.1f} seconds before next request...")
                time.sleep(delay)
        except Exception as e:
            print(f"  ✗ Error fetching {ore_type}: {e}")
            error_logging_to_file(f"Error fetching {ore_type}: {e}")
            # Continue with other ores instead of exiting
            continue
    
    # Step 3: Display results
    print("\n" + "=" * 60)
    print("Scraping Complete!")
    print("=" * 60)
    print(f"\nResults: {ore_mass_dict}")
    print(f"\nSuccessfully scraped {len(ore_mass_dict)} ore types.")
    
    # Display compliance summary
    print("\nCompliance Summary:")
    if crawl_delay:
        print(f"  ✓ Respected crawl-delay: {crawl_delay} seconds")
    elif request_rate:
        requests, seconds = request_rate
        print(f"  ✓ Respected request-rate: {requests} request(s) per {seconds} seconds")
    else:
        print(f"  ✓ Used polite default delays (2-10 seconds)")
        print(f"  ✓ More respectful than typical 1 second crawl-delay")
    
    print("\nLogs saved to:")
    print(f"  - logs/robots_compliance-{time.strftime('%Y-%m-%d')}.log")
    print(f"  - logs/scraper_errors-{time.strftime('%Y-%m-%d')}.log")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
