### Imports ###
import pyshorteners


### Logic ###
def shortener(url):
    s = pyshorteners.Shortener()
    print(s.tinyurl.short(url))


### Core ###
def main():
    url = input("[SYSTEM] Enter URL to be shortened: ")
    shortener(url)


### Execution ###
if __name__ == "__main__":
    main()


"""
~ Notes ~
• Needs pyshorteners -> pip install pyshorteners
• Calls the TinyURL API, so it needs a network connection.
"""
