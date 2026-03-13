@echo off
REM Push ai-mini-news-keywords to GitHub for user hwkxhh

cd /d C:\Users\bisha\.openclaw\workspace\projects\2025-03-ai-mini-3-news-keywords

git init

git add .

git commit -m "2025-03-13: feat: initial news keyword extractor mini project" || echo Commit may already exist.

git branch -M main

git remote remove origin 2>nul
git remote add origin https://github.com/hwkxhh/ai-mini-news-keywords.git

git push -u origin main

pause
