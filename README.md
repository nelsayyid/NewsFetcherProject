# NewsFetcherProject

**What the project does:**
- Connects to an external website and retrieves live WNBA news
- Parses HTML to extract structured headlines.
- Serves results via a custom REST API. (using flask in api.py)
- Packaged into a standalone Windows executable.(run on terminal using commands: python app.py, python api.py)

**Skills demonstrated:**
- Working with external data sources (HTTP requests).
- HTML parsing and data extraction with BeautifulSoup.
- API development and JSON response formatting using Flask.
- Error handling for failed requests and content changes.
- Packaging Python applications for distribution on Windows.

**Challenges overcome:**
- Determining the correct HTML structure of the site.
- Ensuring scraping doesn’t fail if the site layout changes.
- Making the API portable and executable on systems without Python installed.

**What I would do next:**
- Add logging to detect failures.
- Write automated tests.
- Use a scheduler (Task Scheduler) to run daily.
- Store results in a SQLite or cloud database.
- Email or text the daily headlines.
