# Keep your work when the class gets an update

Modules 1–8 are open. The app checks Indian Standard Time on your computer when a page loads. Module 9 opens 26 December 2026 at 19:00 IST, module 10 on 27 December at 19:00 IST. Refresh, then finish the previous check. No download is needed to unlock these included lessons. The source is readable in advance.

## If the trainer publishes changes
1. Stop the app with Ctrl+C. Copy the entire my_work folder outside your project as a backup. Also keep a copy of any submissions. Never commit my_work.
2. If using a ZIP, extract the fresh ZIP into a new folder. Copy your old my_work folder alongside the new app.py. Start that copy. Reopen your project and check its saved answers.
3. If using Git, start from your repository root. Check git status. Save any code changes on a separate branch first. Run these commands only in your own fork cloned as described in START_HERE.md.

```sh
git switch capstone
git fetch upstream
git merge --ff-only upstream/capstone
cd capstone
python app.py
```

If fast-forward fails, do not reset. Use a fresh clone and restore the backup. After any rule change, inspect the first reopened module before exporting again. Git does not back up ignored files.

## Moving from the ZIP to Git
Clone your fork as described in START_HERE.md. Copy my_work into the cloned capstone folder beside app.py. Restart there, check progress and export. The earlier Day 7 folder uses different policy data and is separate. Keep its observations, then enter your own work in the guided labs.
