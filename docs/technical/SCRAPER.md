# Web Scraper Documentation

> **⚠️ EDUCATIONAL USE ONLY**  
> This scraper is for learning web scraping concepts. Always obtain permission before scraping websites and respect their terms of service.

Comprehensive guide to the Space Engineers 2 Wiki ore scraper.

## Overview

The scraper (`SE2-Ores-Scraper.py`) extracts ore mass data from the Space Engineers 2 Wiki using Selenium with anti-detection capabilities.

## How It Works

### Architecture

```
┌─────────────────┐
│  Main Script    │
└────────┬────────┘
         │
    ┌────▼────────┐
    │ Check       │
    │ robots.txt  │  ← NEW: Ethical scraping check
    └────┬────────┘
         │
    ┌────▼────┐
    │ setup_  │
    │ driver()│
    └────┬────┘
         │
    ┌────▼────────┐
    │ Undetected  │
    │ ChromeDriver│
    └────┬────────┘
         │
    ┌────▼────────┐
    │  Selenium   │
    │   Stealth   │
    └────┬────────┘
         │
    ┌────▼────────┐
    │ get_ore_    │
    │   mass()    │
    └────┬────────┘
         │
    ┌────▼────────┐
    │   Output    │
    └─────────────┘
```

### Step-by-Step Process

1. **Check robots.txt** (NEW)
   - Fetches robots.txt from the website
   - Checks if scraping is allowed
   - Reads crawl-delay directive (if present)
   - Reads request-rate directive (if present)
   - Logs compliance status
   - Exits if scraping is disallowed

2. **Calculate Delays** (NEW)
   - Priority 1: Use crawl-delay if specified
   - Priority 2: Calculate from request-rate if specified
   - Priority 3: Use default random delay (2-10 seconds)

3. **Initialize Driver**
   - Creates undetected ChromeDriver instance
   - Configures headless mode
   - Sets educational bot user agent
   - Applies stealth settings

4. **For Each Ore Type**
   - Constructs URL: `https://spaceengineers2.wiki.gg/wiki/{ore_name}`
   - Navigates to page
   - Waits for mass element to load (10 second timeout)
   - Extracts mass value
   - Cleans and converts to float
   - Applies appropriate delay based on robots.txt directives

5. **Output Results**
   - Prints ore mass dictionary to console
   - Shows compliance summary
   - Logs errors to `logs/scraper_errors-{date}.log`
   - Logs robots.txt compliance to `logs/robots_compliance-{date}.log`

## Usage

### Basic Usage

```bash
# Run the scraper
uv run python SE2-Ores-Scraper.py
```

### Expected Output

```
============================================================
Space Engineers 2 Wiki Ore Scraper
Educational Project - Demonstrating Ethical Web Scraping
============================================================

Target website: https://spaceengineers2.wiki.gg
User agent: EducationalBot/0.1.0 (Learning Web Scraping; +https://github.com/yourusername/Selenium-Training)

Step 1: Checking robots.txt compliance...
------------------------------------------------------------
Checking robots.txt at: https://spaceengineers2.wiki.gg/robots.txt
✓ Successfully read robots.txt
✓ Scraping is ALLOWED by robots.txt
✓ Crawl-delay specified: 5.0 seconds
  No request-rate specified

✓ Will respect robots.txt timing directives
  Proceeding with scraping...

Step 2: Scraping ore data...
------------------------------------------------------------
Fetching data for: Iron
  ✓ Iron: 7.5 kg
  Waiting 5.0 seconds before next request...
Fetching data for: Copper
  ✓ Copper: 8.9 kg

============================================================
Scraping Complete!
============================================================

Results: {'Iron': 7.5, 'Copper': 8.9}

Successfully scraped 2 ore types.

Compliance Summary:
  ✓ Respected crawl-delay: 5.0 seconds

Logs saved to:
  - logs/robots_compliance-2026-02-11.log
  - logs/scraper_errors-2026-02-11.log

============================================================
```

### Output with Request-Rate

If the website specifies request-rate instead of crawl-delay:

```
✓ Scraping is ALLOWED by robots.txt
  No crawl-delay specified
✓ Request-rate specified: 1 request(s) per 10 seconds
  (Equivalent to 10.0 seconds between requests)

✓ Will respect robots.txt timing directives
  Proceeding with scraping...
```

### Output with No Timing Directives

If no crawl-delay or request-rate is specified:

```
✓ Scraping is ALLOWED by robots.txt
  No crawl-delay specified
  No request-rate specified

  Using default polite delays (2-10 seconds)
  Proceeding with scraping...
```

### If Scraping is Disallowed

If robots.txt disallows scraping, you'll see:

```
✗ Scraping is DISALLOWED by robots.txt
  Respecting website policies and exiting.

============================================================
Educational Note:
This scraper respects robots.txt directives.
Always check and respect website policies before scraping.
============================================================
```

### Log Files

The scraper creates two log files in the `logs/` directory:

**robots_compliance-{date}.log**
```
2026-02-11 14:30:45 - Checking robots.txt at: https://spaceengineers2.wiki.gg/robots.txt
2026-02-11 14:30:46 - Successfully read robots.txt from https://spaceengineers2.wiki.gg/robots.txt
2026-02-11 14:30:46 - ✓ Allowed: https://spaceengineers2.wiki.gg/wiki/Iron
2026-02-11 14:30:46 - Crawl-delay for '*': 5.0 seconds
2026-02-11 14:30:46 - No request-rate specified in robots.txt
2026-02-11 14:30:46 - Using crawl-delay: 5.0 seconds
2026-02-11 14:30:51 - Using crawl-delay: 5.0 seconds
```

**scraper_errors-{date}.log**
```
2026-02-11 14:30:45 - ERROR: Message: Timeout waiting for element
```

## Configuration

### Adding New Ore Types

Edit the `ore_type_list` in `SE2-Ores-Scraper.py`:

```python
ore_type_list = ["Iron", "Copper", "Gold", "Silver", "Platinum"]
```

**Important**: Ore names must match the wiki URL structure exactly.

### Understanding Space Engineers 2 Wiki robots.txt

The Space Engineers 2 Wiki (spaceengineers2.wiki.gg) has a robots.txt that states:

> "We're OK with archiving software as long as it's not flooding the network"

They specify a minimum 1 second crawl-delay for archiving bots. Our scraper:
- Uses a default 2-10 second random delay (MORE polite than their 1s minimum)
- Respects any crawl-delay directives if specified
- Identifies itself as an educational bot
- Logs all compliance checks

**This means our scraper is MORE respectful than required!**

### Adjusting Delays

Modify the delay range to change scraping speed:

```python
# Current: 1-10 seconds
time.sleep(random.uniform(1, 10))

# Faster (less polite): 0.5-3 seconds
time.sleep(random.uniform(0.5, 3))

# Slower (more polite): 5-15 seconds
time.sleep(random.uniform(5, 15))
```

**Recommendation**: Keep delays reasonable to avoid overwhelming the server.

### Changing Output Format

#### Save to CSV

```python
import csv

# After collecting ore_mass_dict
with open('scraperesults/ores.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Ore', 'Mass'])
    for ore, mass in ore_mass_dict.items():
        writer.writerow([ore, mass])
```

#### Save to JSON

```python
import json

with open('scraperesults/ores.json', 'w') as f:
    json.dump(ore_mass_dict, f, indent=2)
```

## Anti-Detection Features

### Undetected ChromeDriver

**Purpose**: Bypasses Cloudflare and other bot detection systems

**How it works**:
- Patches ChromeDriver to remove automation indicators
- Randomizes browser fingerprints
- Mimics real user behavior

**Configuration**:
```python
opts = uc.ChromeOptions()
opts.headless = True  # Run without GUI
opts.add_argument("--no-sandbox")  # Required for some environments
opts.add_argument("--disable-dev-shm-usage")  # Prevents memory issues

driver = uc.Chrome(options=opts, use_subprocess=False)
```

### Selenium Stealth

**Purpose**: Additional layer of anti-detection

**Features**:
- Masks WebDriver property
- Spoofs browser properties
- Randomizes user agent
- Hides automation indicators

**Configuration**:
```python
stealth.stealth(driver,
    languages=["en-US", "en"],
    vendor="Google Inc.",
    platform="Win32",
    webgl_vendor="Intel Inc.",
    webgl_renderer="Intel Iris OpenGL Engine",
    use_webdriver=True
)
```

### Random Delays

**Purpose**: Mimics human browsing patterns

**Implementation**:
```python
time.sleep(random.uniform(1, 10))
```

**Why it matters**:
- Humans don't navigate instantly
- Prevents rate limiting
- Reduces server load
- More ethical scraping

## Selectors and Page Structure

### Current Selectors

```python
# Mass row container
By.CLASS_NAME, "druid-row-mass"

# Mass value
By.CLASS_NAME, "druid-data-mass"
```

### If Wiki Structure Changes

1. **Inspect the page**:
   - Open browser developer tools (F12)
   - Navigate to ore page
   - Find the mass element
   - Note the class name or CSS selector

2. **Update selectors**:
   ```python
   # Old
   mass_element = driver.find_element(By.CLASS_NAME, "druid-data-mass")
   
   # New (example)
   mass_element = driver.find_element(By.CSS_SELECTOR, ".ore-info .mass-value")
   ```

3. **Test thoroughly**:
   ```bash
   uv run python SE2-Ores-Scraper.py
   ```

### Debugging Selectors

Add these lines to save page source:

```python
# Save HTML for inspection
with open("scraperesults/page_source.html", "w", encoding="utf-8") as f:
    f.write(driver.page_source)

# Save screenshot
driver.save_screenshot("scraperesults/page.png")
```

## Error Handling

### Common Errors

#### 1. Timeout Error

**Error**: `TimeoutException: Message: Timeout waiting for element`

**Causes**:
- Page loads slowly
- Element selector changed
- Network issues
- Bot detection triggered

**Solutions**:
```python
# Increase timeout
element = WebDriverWait(driver, 20).until(  # Changed from 10
    EC.presence_of_element_located((By.CLASS_NAME, "druid-row-mass"))
)

# Add retry logic
for attempt in range(3):
    try:
        mass = get_ore_mass(ore_type)
        break
    except TimeoutException:
        if attempt == 2:
            raise
        time.sleep(5)
```

#### 2. Element Not Found

**Error**: `NoSuchElementException: Unable to locate element`

**Causes**:
- Selector is incorrect
- Page structure changed
- JavaScript hasn't loaded

**Solutions**:
```python
# Wait for element
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "target"))
)

# Use more specific selector
element = driver.find_element(By.CSS_SELECTOR, "div.ore-info span.mass")
```

#### 3. Connection Refused

**Error**: `WebDriverException: chrome not reachable`

**Causes**:
- Chrome not installed
- ChromeDriver version mismatch
- Browser crashed

**Solutions**:
```bash
# Update Chrome
sudo apt update && sudo apt upgrade google-chrome-stable

# Clear ChromeDriver cache
rm -rf ~/.wdm/
```

### Error Logging

The scraper logs errors with timestamps:

```python
def error_logging_to_file(error_message):
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    with open("scraper_errors.log", "a", encoding="utf-8") as error_file:
        error_file.write(f"{current_time} - ERROR: {error_message}\n")
```

**View logs**:
```bash
cat scraper_errors.log
tail -f scraper_errors.log  # Follow in real-time
```

## Advanced Features

### Scraping Multiple Data Points

Extend to extract more than just mass:

```python
def get_ore_data(oretype):
    driver = setup_driver()
    ore_page = urljoin(BASE_URL, f"/wiki/{oretype}")
    driver.get(ore_page)
    
    # Wait for page load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "druid-row-mass"))
    )
    
    # Extract multiple fields
    mass = driver.find_element(By.CLASS_NAME, "druid-data-mass").text
    volume = driver.find_element(By.CLASS_NAME, "druid-data-volume").text
    rarity = driver.find_element(By.CLASS_NAME, "druid-data-rarity").text
    
    driver.quit()
    
    return {
        "mass": float(re.sub(r'[^\d.]', '', mass)),
        "volume": float(re.sub(r'[^\d.]', '', volume)),
        "rarity": rarity.strip()
    }
```

### Parallel Scraping

Use multiprocessing for faster scraping:

```python
from multiprocessing import Pool

def scrape_ore(ore_type):
    try:
        mass = get_ore_mass(ore_type)
        return (ore_type, mass)
    except Exception as e:
        error_logging_to_file(f"{ore_type}: {e}")
        return (ore_type, None)

# Parallel execution
with Pool(processes=4) as pool:
    results = pool.map(scrape_ore, ore_type_list)
    ore_mass_dict = dict(results)
```

**Warning**: Parallel scraping increases server load. Use responsibly!

### Pagination Support

If scraping multiple pages:

```python
def scrape_all_ores():
    driver = setup_driver()
    driver.get(f"{BASE_URL}/wiki/Ores")
    
    # Find all ore links
    ore_links = driver.find_elements(By.CSS_SELECTOR, ".ore-list a")
    ore_names = [link.text for link in ore_links]
    
    driver.quit()
    
    # Scrape each ore
    results = {}
    for ore_name in ore_names:
        results[ore_name] = get_ore_mass(ore_name)
        time.sleep(random.uniform(1, 10))
    
    return results
```

## Ethical Scraping Guidelines

### robots.txt Compliance (IMPLEMENTED)

The scraper now automatically checks and respects robots.txt:

**Directives Supported**:
1. **User-agent**: Checks if scraping is allowed for specific or all bots
2. **Allow/Disallow**: Respects URL access rules
3. **Crawl-delay**: Respects specified delay between requests
4. **Request-rate**: Calculates delay from request rate limits

**How it works**:
```python
from urllib.robotparser import RobotFileParser

# Check robots.txt before scraping
rp = RobotFileParser()
rp.set_url("https://example.com/robots.txt")
rp.read()

# Check if URL is allowed
if rp.can_fetch("*", "https://example.com/page"):
    # Check for crawl-delay
    delay = rp.crawl_delay("*")
    if delay:
        time.sleep(delay)
    
    # Check for request-rate
    rate = rp.request_rate("*")
    if rate:
        delay = rate.seconds / rate.requests
        time.sleep(delay)
    
    # Proceed with scraping
    pass
else:
    # Exit and respect the restriction
    sys.exit(0)
```

**What the scraper does**:
1. Fetches robots.txt at startup
2. Checks if scraping is allowed
3. Reads crawl-delay directive (if present)
4. Reads request-rate directive (if present)
5. Calculates appropriate delay:
   - Priority 1: Use crawl-delay
   - Priority 2: Calculate from request-rate
   - Priority 3: Use default polite delay (2-10 seconds)
6. Logs all compliance checks
7. Exits gracefully if disallowed
8. Continues only if allowed

**Log file**: `logs/robots_compliance-{date}.log`

### Delay Priority System (IMPLEMENTED)

The scraper uses a smart delay system:

```
1. Crawl-delay (if specified in robots.txt)
   ↓
2. Request-rate (if specified in robots.txt)
   ↓
3. Default random delay (2-10 seconds)
```

**Examples**:
- `Crawl-delay: 5` → Wait 5 seconds between requests
- `Request-rate: 1/10` → Wait 10 seconds between requests
- No directive → Wait 2-10 seconds (random)

### Do's

✅ **Respect robots.txt** (AUTOMATED)
- The scraper automatically checks robots.txt
- Exits if scraping is disallowed
- Logs all compliance checks

✅ **Respect crawl-delay** (AUTOMATED)
- Automatically reads and respects crawl-delay directive
- Takes priority over default delays

✅ **Respect request-rate** (AUTOMATED)
- Automatically reads and respects request-rate directive
- Calculates appropriate delay from rate limits

✅ **Use reasonable delays** (IMPLEMENTED)
- Minimum 1 second between requests
- Random intervals to appear human
- Respect server resources

✅ **Identify your bot** (IMPLEMENTED)
```python
# The scraper now uses a proper user agent
USER_AGENT = "EducationalBot/0.1.0 (Learning Web Scraping; +https://github.com/yourname/project)"
opts.add_argument(f"user-agent={USER_AGENT}")
```

**Benefits**:
- Website owners can identify your bot
- Shows you're being transparent
- Allows website owners to contact you if needed
- Demonstrates professional scraping practices

✅ **Cache results**
- Don't re-scrape unchanged data
- Store results locally
- Check last-modified headers

✅ **Handle errors gracefully**
- Don't retry indefinitely
- Back off on errors
- Log issues for debugging

### Don'ts

❌ **Don't overwhelm servers**
- No parallel requests without permission
- No rapid-fire requests
- Respect rate limits

❌ **Don't scrape personal data**
- Only public information
- No user profiles or private data
- Respect privacy

❌ **Don't bypass authentication**
- No credential stuffing
- No session hijacking
- No paywall circumvention

❌ **Don't ignore blocks**
- If blocked, stop scraping
- Don't rotate IPs to evade
- Contact site owner if needed

❌ **Don't violate terms of service**
- Read and respect ToS
- Get permission if unsure
- Use official APIs when available

## Legal Considerations

> **⚠️ IMPORTANT: Educational Project Disclaimer**  
> This project is for educational purposes only. The information below is for learning about legal considerations in web scraping, not legal advice.

### Copyright

- Facts (ore mass values) are not copyrightable
- Presentation and compilation may be protected
- Respect copyright notices

### Terms of Service

- Review wiki's terms of service
- Some sites prohibit scraping
- Violation may result in legal action

### Fair Use

- Educational and research purposes generally okay
- Commercial use may require permission
- Transformative use is stronger defense

### Best Practice

When in doubt:
1. Check for an official API
2. Contact the website owner
3. Consult legal counsel
4. Err on the side of caution

## Performance Optimization

### Current Performance

- ~10-20 seconds per ore
- Sequential processing
- Headless mode enabled

### Optimization Strategies

1. **Reuse browser instance**:
   ```python
   driver = setup_driver()
   for ore in ore_type_list:
       # Use same driver
       pass
   driver.quit()
   ```

2. **Reduce timeouts**:
   ```python
   driver.implicitly_wait(5)  # Instead of 10
   ```

3. **Disable images**:
   ```python
   prefs = {"profile.managed_default_content_settings.images": 2}
   opts.add_experimental_option("prefs", prefs)
   ```

4. **Use faster selectors**:
   - ID selectors are fastest
   - CSS selectors are fast
   - XPath is slower

## Troubleshooting

### Scraper hangs

**Check**:
- Network connectivity
- Wiki accessibility
- Timeout values

**Solution**:
```python
# Add overall timeout
import signal

def timeout_handler(signum, frame):
    raise TimeoutError("Scraper timeout")

signal.signal(signal.SIGALRM, timeout_handler)
signal.alarm(60)  # 60 second timeout
```

### Inconsistent results

**Causes**:
- Dynamic content loading
- A/B testing on website
- Cached vs fresh content

**Solution**:
```python
# Clear cache
opts.add_argument("--disable-cache")

# Disable cookies
opts.add_argument("--disable-cookies")
```

### Memory leaks

**Cause**: Not closing browser instances

**Solution**:
```python
try:
    driver = setup_driver()
    # Scraping logic
finally:
    driver.quit()  # Always close
```

## Future Enhancements

- [ ] Database storage for results
- [ ] Scheduling (cron jobs)
- [ ] Change detection
- [ ] Email notifications
- [ ] Web dashboard
- [ ] API endpoint
- [ ] More ore properties
- [ ] Historical data tracking

## Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Undetected ChromeDriver](https://github.com/ultrafunkamsterdam/undetected-chromedriver)
- [Selenium Stealth](https://github.com/diprajpatra/selenium-stealth)
- [Web Scraping Best Practices](https://www.scrapehero.com/web-scraping-best-practices/)
