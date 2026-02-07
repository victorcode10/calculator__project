# 🧮 PROJECT 1: Simple Calculator Functions

## 📋 Project Overview
This project contains basic calculator functions in Python. You will use this project to practice Git commands from the very beginning.

---

## 🎯 Learning Objectives
By completing this project, you will learn:
- ✅ How to initialize a Git repository
- ✅ How to stage files with `git add`
- ✅ How to commit changes with meaningful messages
- ✅ How to check status with `git status`
- ✅ How to view commit history with `git log`
- ✅ How to create a GitHub repository
- ✅ How to connect local repo to GitHub
- ✅ How to push code to GitHub
- ✅ How to make changes and push updates

---

## 📁 Files in This Project
```
project_1_calculator/
│
├── calculator.py    ← Python file with calculator functions
└── README.md        ← This file (instructions)
```

---

## ⚙️ Prerequisites
Before starting, make sure you have:
1. ✅ Git installed on your computer
2. ✅ A GitHub account
3. ✅ Git configured with your name and email

**If not configured yet, run:**
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

**Verify configuration:**
```bash
git config --global user.name
git config --global user.email
```

---

## 🚀 STEP-BY-STEP GIT INSTRUCTIONS

### STEP 1: Test the Python File First ✅

Before using Git, let's make sure the code works!

```bash
# Navigate to the project folder
cd project_1_calculator

# Run the calculator
python calculator.py
```

**Expected Output:**
```
==================================================
SIMPLE CALCULATOR
==================================================

5 + 3 = 8
10 - 4 = 6
7 * 6 = 42
15 / 3 = 5.0
2 ^ 8 = 256

==================================================
All calculations completed successfully!
==================================================
```

✅ If you see this output, the code works! Proceed to Step 2.

---

### STEP 2: Initialize Git Repository 🎬

Now let's start tracking this project with Git.

```bash
# Make sure you're in the project_1_calculator folder
pwd

# Initialize Git
git init
```

**Expected Output:**
```
Initialized empty Git repository in /path/to/project_1_calculator/.git/
```

**What happened?**
- Git created a hidden `.git` folder
- This folder will track all your changes
- Your project is now a Git repository!

---

### STEP 3: Check Repository Status 📊

```bash
git status
```

**Expected Output:**
```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
        calculator.py

nothing added to commit but untracked files present
```

**What does this mean?**
- 🔴 Red files = Git sees them but is NOT tracking them yet
- We need to tell Git to track these files

---

### STEP 4: Stage Files with `git add` 📦

Staging means: "Prepare these files for the next commit (save point)"

**Option A: Add files one by one**
```bash
git add calculator.py
git add README.md
```

**Option B: Add all files at once (RECOMMENDED)**
```bash
git add .
```

**Check status again:**
```bash
git status
```

**Expected Output:**
```
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   README.md
        new file:   calculator.py
```

**What happened?**
- 🟢 Green files = Ready to commit!
- Files are now "staged"

---

### STEP 5: Create Your First Commit 🎉

A commit is like a "save point" or "snapshot" of your project.

```bash
git commit -m "Initial commit: Add calculator functions"
```

**Expected Output:**
```
[main (root-commit) abc1234] Initial commit: Add calculator functions
 2 files changed, 120 insertions(+)
 create mode 100644 README.md
 create mode 100644 calculator.py
```

**Commit Message Best Practices:**
- ✅ Use present tense: "Add feature" not "Added feature"
- ✅ Be descriptive but concise
- ✅ Start with a verb: Add, Fix, Update, Remove

**Good Examples:**
```
✅ "Initial commit: Add calculator functions"
✅ "Add divide function"
✅ "Fix division by zero error"
✅ "Update function documentation"
```

**Bad Examples:**
```
❌ "first commit"
❌ "changes"
❌ "updated stuff"
❌ "asdf"
```

---

### STEP 6: View Commit History 📜

```bash
# Detailed view
git log

# Simple one-line view (RECOMMENDED)
git log --oneline
```

**Expected Output (oneline):**
```
abc1234 Initial commit: Add calculator functions
```

**What you see:**
- `abc1234` = Commit ID (unique identifier)
- Rest = Your commit message

---

### STEP 7: Create a GitHub Repository 🌐

Now let's upload your code to GitHub (the cloud)!

1. **Go to GitHub:** https://github.com
2. **Click the "+" icon** (top right) → "New repository"
3. **Fill in the details:**
   - **Repository name:** `calculator-functions`
   - **Description:** "Simple calculator functions - Git practice project 1"
   - **Visibility:** Public
   - ⚠️ **DO NOT** check "Add a README file"
   - ⚠️ **DO NOT** add .gitignore or license
4. **Click "Create repository"**

---

### STEP 8: Connect Local Repository to GitHub 🔗

After creating the repository, GitHub will show you commands. Copy them!

```bash
# Add GitHub as a remote destination
git remote add origin https://github.com/YOUR_USERNAME/calculator-functions.git

# Verify remote was added
git remote -v
```

**Expected Output:**
```
origin  https://github.com/YOUR_USERNAME/calculator-functions.git (fetch)
origin  https://github.com/YOUR_USERNAME/calculator-functions.git (push)
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

---

### STEP 9: Push Code to GitHub ⬆️

```bash
# Rename branch to main (if needed)
git branch -M main

# Push code to GitHub
git push -u origin main
```

**Expected Output:**
```
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 8 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (4/4), 1.23 KiB | 1.23 MiB/s, done.
Total 4 (delta 0), reused 0 (delta 0)
To https://github.com/YOUR_USERNAME/calculator-functions.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

🎉 **Success! Your code is now on GitHub!**

---

### STEP 10: Verify on GitHub ✅

1. Go to: `https://github.com/YOUR_USERNAME/calculator-functions`
2. You should see:
   - ✅ `calculator.py`
   - ✅ `README.md`
   - ✅ Your commit message
   - ✅ Commit history

---

## 🔄 PRACTICE: Making Changes and Pushing Updates

Now let's practice the daily workflow: **Edit → Add → Commit → Push**

### Exercise 1: Add a New Function

**1. Edit `calculator.py`** - Add this new function:

```python
def square_root(a):
    """
    Calculate square root of a number
    
    Args:
        a (float): Number to calculate square root of
    
    Returns:
        float: Square root of a
    
    Raises:
        ValueError: If a is negative
    """
    if a < 0:
        raise ValueError("Cannot calculate square root of negative number!")
    return a ** 0.5
```

**2. Test it:**
```bash
python calculator.py
```

**3. Check what changed:**
```bash
git status
```

**Expected:**
```
On branch main
Changes not staged for commit:
        modified:   calculator.py
```

**4. See exact changes:**
```bash
git diff calculator.py
```

**5. Stage the changes:**
```bash
git add calculator.py
```

**6. Commit:**
```bash
git commit -m "Add square root function"
```

**7. Push to GitHub:**
```bash
git push
```

**8. Verify on GitHub:**
- Refresh your GitHub repository page
- Click on `calculator.py`
- You should see the new function!
- Click "Commits" to see your history

---

### Exercise 2: Add Another Function

**Add this function to `calculator.py`:**

```python
def percentage(value, total):
    """
    Calculate percentage
    
    Args:
        value (float): Part value
        total (float): Total value
    
    Returns:
        float: Percentage
    """
    if total == 0:
        raise ValueError("Total cannot be zero!")
    return (value / total) * 100
```

**Then:**
```bash
git status
git add calculator.py
git commit -m "Add percentage calculation function"
git push
```

---

## 📊 View Your Commit History

```bash
# See all commits
git log --oneline

# See last 3 commits
git log --oneline -3
```

**You should see something like:**
```
xyz789 Add percentage calculation function
def456 Add square root function
abc123 Initial commit: Add calculator functions
```

---

## 🎯 IMPORTANT GIT COMMANDS SUMMARY

```bash
# Setup (once per computer)
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Starting a project
git init                           # Initialize repository
git status                         # Check what's changed
git add .                          # Stage all files
git commit -m "message"            # Create save point

# Connecting to GitHub (once per project)
git remote add origin [URL]        # Connect to GitHub
git push -u origin main            # First push

# Daily workflow
git status                         # See changes
git add .                          # Stage changes
git commit -m "description"        # Save point
git push                           # Upload to GitHub

# Viewing history
git log --oneline                  # See commit history
git diff filename                  # See exact changes
```

---

## ✅ Checklist: Did You Complete Everything?

- [ ] Tested the Python file and it works
- [ ] Initialized Git with `git init`
- [ ] Staged files with `git add .`
- [ ] Created first commit
- [ ] Viewed commit history with `git log --oneline`
- [ ] Created GitHub repository
- [ ] Connected local repo to GitHub
- [ ] Pushed code to GitHub
- [ ] Verified files on GitHub
- [ ] Made at least 2 changes (added 2 functions)
- [ ] Committed and pushed each change
- [ ] Can see all commits on GitHub

---

## 🎉 Congratulations!

You've successfully:
- ✅ Created your first Git repository
- ✅ Made multiple commits
- ✅ Pushed code to GitHub
- ✅ Practiced the complete Git workflow

**You're now ready for Project 2!** 🚀

---

## 🆘 Common Issues & Solutions

### Issue 1: "fatal: not a git repository"
**Solution:** You're not in the project folder. Run:
```bash
cd project_1_calculator
```

### Issue 2: "nothing to commit"
**Solution:** You forgot to make changes or forgot `git add`

### Issue 3: "Permission denied"
**Solution:** Wrong GitHub URL. Use HTTPS:
```bash
git remote set-url origin https://github.com/USERNAME/repo-name.git
```

### Issue 4: "Everything up-to-date"
**Solution:** You didn't commit. Run:
```bash
git add .
git commit -m "your message"
git push
```

---

## 📚 Next Steps

Move on to **Project 2: Data Processor** to practice Git again with a different project!
