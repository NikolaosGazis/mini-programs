### Libraries/Packages ###
import pyshorteners


### Functions/Methods ###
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
