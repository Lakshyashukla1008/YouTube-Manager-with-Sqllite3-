# YouTube Videos Manager

## Overview
A simple Python command-line application to manage a list of YouTube videos. It allows you to **add, list, update, and delete** videos with their names and durations. Data is stored persistently in a SQLite database (`youtube_videos.db`).

Built with Python standard library (no external dependencies).

## Features
- **List Videos**: View all videos with ID, name, and time.
- **Add Video**: Insert new video name and duration.
- **Update Video**: Modify name and time by ID.
- **Delete Video**: Remove video by ID.
- Persistent storage using SQLite.

## Installation
1. Ensure Python 3.x is installed.
2. No pip installs needed (uses `sqlite3` from stdlib).
3. Clone/open this directory.

## Usage
Run the app:
```
python YouTube.py
```

### Menu Options
```
1: List off all videos
2: Add a Youtube video
3: Update a YouTube video
4: Delete a YouTube video
5: Exit  (Note: Menu shows '1: Exit' - use 5)
```
- Follow prompts for inputs (e.g., video ID is integer from list).

### Database Schema
Table: `videos`
| Column | Type | Constraints |
|--------|------|-------------|
| id     | INTEGER | PRIMARY KEY |
| name   | TEXT   | NOT NULL   |
| time   | TEXT   | NOT NULL   |

DB file: `youtube_videos.db` (auto-created).

## Example Run
```
1: List off all videos
*................................................................................
(1, 'Sample Video', '10:00')

Enter your Choice: 2
Enter the video Name: New Video
Enter the video Time: 5:30
```

## Known Issues
- Menu typo: Shows "1: Exit" but exit is choice "5".
- Typos in code/prompts: "Enetr" → "Enter", "curupt" → "corrupt".
- No input validation (e.g., invalid ID crashes).
- List header "off all videos" typo.

## Future Improvements
- Fix bugs/typos.
- Add search/filter.
- Input validation.
- Export to CSV/JSON.

## License
MIT (or public domain).
