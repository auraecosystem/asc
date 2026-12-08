# 1. Create a fork of the repository (the fork button is on the upper right corner on GitHub)

# 2. Clone the repository to your local machine, replace <fork url> with your own fork.   
git clone <https://github.com/auraecosystem/asc.git>
cd asc/

# 3. Create a branch to track your work
git checkout -b asc

# 4. install dependencies 
pip install -r requirements.txt

# 5. Make your changes to the code
# See "Adding Your Files" in the readme for details
# ...

# 6. Preview your changes, in the root of the repo run
mkdocs serve
python -m pip install -r requirements.txt

python tools/asc.py examples/document.asc

python -m unittest discover -s tests -v
