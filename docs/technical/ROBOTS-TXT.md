# robots.txt Examples and Scraper Behavior

This document shows how the scraper responds to different robots.txt configurations.

## Example 1: Basic Allow/Disallow

### robots.txt
```
User-agent: *
Disallow: /admin/
Disallow: /private/
Allow: /wiki/
```

### Scraper Behavior
```
✓ Scraping is ALLOWED by robots.txt
  No crawl-delay specified
  No request-rate specified

  Using default polite delays (2-10 seconds)
  Proceeding with scraping...
```

**Result**: Scraper proceeds with default random delays (2-10 seconds)

---

## Example 2: With Crawl-Delay

### robots.txt
```
User-agent: *
Crawl-delay: 5
Allow: /wiki/
```

### Scraper Behavior
```
✓ Scraping is ALLOWED by robots.txt
✓ Crawl-delay specified: 5.0 seconds
  No request-rate specified

✓ Will respect robots.txt timing directives
  Proceeding with scraping...

...

Compliance Summary:
  ✓ Respected crawl-delay: 5.0 seconds
```

**Result**: Scraper waits exactly 5 seconds between requests

---

## Example 3: With Request-Rate

### robots.txt
```
User-agent: *
Request-rate: 1/10
Allow: /wiki/
```

### Scraper Behavior
```
✓ Scraping is ALLOWED by robots.txt
  No crawl-delay specified
✓ Request-rate specified: 1 request(s) per 10 seconds
  (Equivalent to 10.0 seconds between requests)

✓ Will respect robots.txt timing directives
  Proceeding with scraping...

...

Compliance Summary:
  ✓ Respected request-rate: 1 request(s) per 10 seconds
```

**Result**: Scraper waits 10 seconds between requests (10 seconds / 1 request)

---

## Example 4: Both Crawl-Delay and Request-Rate

### robots.txt
```
User-agent: *
Crawl-delay: 3
Request-rate: 1/10
Allow: /wiki/
```

### Scraper Behavior
```
✓ Scraping is ALLOWED by robots.txt
✓ Crawl-delay specified: 3.0 seconds
✓ Request-rate specified: 1 request(s) per 10 seconds
  (Equivalent to 10.0 seconds between requests)

✓ Will respect robots.txt timing directives
  Proceeding with scraping...

...

Compliance Summary:
  ✓ Respected crawl-delay: 3.0 seconds
```

**Result**: Crawl-delay takes priority, scraper waits 3 seconds between requests

**Priority Order**:
1. Crawl-delay (3 seconds) ← Used
2. Request-rate (10 seconds)
3. Default (2-10 seconds)

---

## Example 5: Specific User-Agent Rules

### robots.txt
```
User-agent: *
Crawl-delay: 10
Disallow: /

User-agent: EducationalBot
Crawl-delay: 2
Allow: /wiki/
```

### Scraper Behavior
```
✓ Scraping is ALLOWED by robots.txt
✓ Crawl-delay specified: 2.0 seconds
  No request-rate specified

✓ Will respect robots.txt timing directives
  Proceeding with scraping...

...

Compliance Summary:
  ✓ Respected crawl-delay: 2.0 seconds
```

**Result**: Scraper uses the specific EducationalBot rules (2 second delay, /wiki/ allowed)

---

## Example 6: Disallowed Scraping

### robots.txt
```
User-agent: *
Disallow: /
```

### Scraper Behavior
```
✗ Scraping is DISALLOWED by robots.txt
  Respecting website policies and exiting.

============================================================
Educational Note:
This scraper respects robots.txt directives.
Always check and respect website policies before scraping.
============================================================
```

**Result**: Scraper exits immediately without scraping

---

## Example 7: No robots.txt File

### robots.txt
(File doesn't exist - 404 error)

### Scraper Behavior
```
⚠ Warning: Could not read robots.txt: HTTP Error 404: Not Found
  This might mean the site has no robots.txt file.
⚠ No robots.txt found - proceeding with caution
  Note: Absence of robots.txt doesn't mean scraping is allowed.
  Always check website terms of service.
  Using default polite delays (2-10 seconds)
```

**Result**: Scraper proceeds with default delays but warns user

---

## Example 8: Complex Request-Rate

### robots.txt
```
User-agent: *
Request-rate: 5/60
Allow: /wiki/
```

### Scraper Behavior
```
✓ Scraping is ALLOWED by robots.txt
  No crawl-delay specified
✓ Request-rate specified: 5 request(s) per 60 seconds
  (Equivalent to 12.0 seconds between requests)

✓ Will respect robots.txt timing directives
  Proceeding with scraping...

...

Compliance Summary:
  ✓ Respected request-rate: 5 request(s) per 60 seconds
```

**Result**: Scraper waits 12 seconds between requests (60 seconds / 5 requests)

---

## Priority System Summary

The scraper uses this priority order for determining delays:

```
1. Crawl-delay directive
   ↓ (if not present)
2. Request-rate directive
   ↓ (if not present)
3. Default random delay (2-10 seconds)
```

### Why This Order?

1. **Crawl-delay** is the most explicit directive - it directly states the delay
2. **Request-rate** requires calculation but is still explicit
3. **Default delay** is used when no directives are present

---

## Educational Notes

### What is Crawl-delay?

`Crawl-delay` specifies the minimum number of seconds between requests:

```
Crawl-delay: 5
```
= Wait at least 5 seconds between requests

### What is Request-rate?

`Request-rate` specifies how many requests can be made in a time period:

```
Request-rate: 1/10
```
= 1 request per 10 seconds = 10 second delay

```
Request-rate: 5/60
```
= 5 requests per 60 seconds = 12 second delay (60/5)

### Why Respect These Directives?

1. **Legal**: Respecting robots.txt is considered best practice
2. **Ethical**: Shows respect for website owners' wishes
3. **Technical**: Prevents overwhelming servers
4. **Practical**: Reduces chance of being blocked

---

## Example 9: Space Engineers 2 Wiki (Real Example)

### robots.txt
```
# (simplified - actual file has more rules)

User-agent: *
Allow: /

# Crawl-Delay
# Some bots don't understand this directive and will get very confused and break
# We're OK with archiving software as long as it's not flooding the network

User-agent: SiteSucker
Crawl-delay: 1
```

### Scraper Behavior

Since our scraper uses user-agent "EducationalBot" (not SiteSucker), it doesn't have a specific crawl-delay:

```
✓ Scraping is ALLOWED by robots.txt
  No crawl-delay specified for our bot
  No request-rate specified

  No timing directives for our bot
  Using default polite delays (2-10 seconds)
  Note: This is MORE respectful than typical 1s crawl-delay
  Proceeding with scraping...

...

Compliance Summary:
  ✓ Used polite default delays (2-10 seconds)
  ✓ More respectful than typical 1 second crawl-delay
```

### Analysis

**What the robots.txt tells us**:
- The site is okay with archiving/scraping
- They want at least 1 second between requests (shown by SiteSucker example)
- They don't want to be "flooded"

**How our scraper responds**:
- Uses 2-10 second random delays (MINIMUM 2 seconds)
- This is 2x-10x more polite than their stated minimum
- Identifies itself clearly as an educational bot
- Logs all activity for transparency

**Why this is good**:
1. We're MORE respectful than required
2. We're transparent about our identity
3. We're definitely not "flooding" the network
4. We're following the spirit of their policy

---

## Example 10: Being More Polite Than Required

You can test how the scraper responds to different robots.txt configurations:

1. Create a test website with different robots.txt
2. Update `BASE_URL` in the scraper
3. Run the scraper and observe behavior
4. Check `logs/robots_compliance-{date}.log` for details

---

**Last Updated**: February 11, 2026  
**Version**: 0.1.0


---

## Example 10: Being More Polite Than Required

### Scenario
A website has `Crawl-delay: 1` for some bots, but not for yours.

### Best Practice
Use a delay LONGER than the minimum specified, even if it doesn't apply to you.

### Our Scraper's Approach
```python
# Default delays
default_min = 2.0  # 2x the typical 1s crawl-delay
default_max = 10.0 # 10x the typical 1s crawl-delay
```

**Why?**
1. Shows respect for website resources
2. Reduces risk of being blocked
3. Demonstrates ethical scraping
4. Follows the spirit, not just the letter, of the rules

**Educational Lesson**: Being MORE polite than required is always better than being just barely compliant. It shows professionalism and respect for the website owners.

---

## Key Takeaways

1. **Always check robots.txt** - It's the first step in ethical scraping
2. **Respect all directives** - Allow/Disallow, Crawl-delay, Request-rate
3. **Be more polite than required** - Use longer delays than minimums
4. **Identify your bot** - Use a descriptive user agent
5. **Log everything** - Transparency is important
6. **When in doubt, be more cautious** - Better safe than blocked

---
