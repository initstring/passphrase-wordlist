#!/usr/bin/env python3

"""
Know Your Meme Scraper
Grabs all titles from https://knowyourmeme.com

Sends output to stdout.

Used to feed into password cracking wordlists like
https://github.com/initstring/passphrase-wordlist

Code by initstring
"""

import html
import itertools
import re
import sys
import time
import urllib.request

# The "all" URL allows autoscrolling
KYM_URL = 'https://knowyourmeme.com/memes/all/page'

# Regex to grab all formatted titles
RE_TITLE = re.compile(r'<h3[^>]*>\s*(.*?)\s*</h3>')

# Need real headers to get past WAF
HEADERS = {'User-Agent': 'Mozilla/5.0'}

# Sleep to avoid IP ban
SLEEP = 3

def scrape_pages():
    """
    Loops through all pages of kym
    """
    phrases = set()

    for page in itertools.count():
        # Build the URL based on auto-scroll behaviour
        req = urllib.request.Request(f"{KYM_URL}/{page}", headers=HEADERS)
        try:
            response = urllib.request.urlopen(req)
        except urllib.error.HTTPError as e:
            # Check for IP ban
            if e.code == 403:
                sys.exit("\n[!] You have been IP banned. Oops.")

            # Return if no more results
            if e.code == 404:
                print(f"\n[*] Reached end of line at page {page}. Exiting", file=sys.stderr)
                return phrases

        # Grab phrases from the raw text and add to set
        new_phrases = set(RE_TITLE.findall(response.read().decode()))
        for new_phrase in new_phrases - phrases:
            print(html.unescape(new_phrase))
        phrases.update(new_phrases)

        # Update the patiently waiting user
        sys.stderr.write(f"[*] Page: {page}, Phrases: {len(new_phrases)}, Unique Phrases: {len(phrases)}\r")
        sys.stderr.flush()

        # Sleep to avoid IP ban
        time.sleep(SLEEP)


def main():
    """
    Main program function
    """
    print("[*] Scraping all pages of KYM...", file=sys.stderr)
    scrape_pages()


if __name__ == "__main__":
    main()
