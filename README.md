# Explore Nepal – Travel & Tourism Website (Group C)

Folder layout follows the **Planning → Analysis → Design → Implementation** (SDLC) format.

```
ExploreNepal/
<<<<<<< HEAD
├── 1_Planning/            System Request, Feasibility, Staffing Plan (RACI), Project Standards, Risk Assessment
├── 2_Analysis/            SRS, Use Case Model, Context Model, RTM
├── 3_Design/              Architecture, Database (ER), UI Wireframes
├── 4_Implementation/      Working Django project  (run it from here)
├── 5_Testing/             Test plan + test cases TC-01..TC-10
├── 6_Final_Documentation/ Report, presentation, repo freeze checklist
=======
├── Planning/            System Request, Feasibility, Staffing Plan (RACI), Project Standards, Risk Assessment
├── Analysis/            SRS, Use Case Model, Context Model, RTM
├── Design/              Architecture, Database (ER), UI Wireframes
├── Implementation/      Working Django project  (run it from here)
├── Testing/             Test plan + test cases TC-01..TC-10
├── Final_Documentation/ Report, presentation, repo freeze checklist
>>>>>>> cd3fdd573df66ea204589529f5e97f551b89297b
├── TEAM_ROLES.md          Who adds which file
├── .gitignore
```

## Run locally
```bash
<<<<<<< HEAD
cd 4_Implementation
=======
cd Implementation
>>>>>>> cd3fdd573df66ea204589529f5e97f551b89297b
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo      # sample Nepal destinations, transport, hotels
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000 (public) and http://127.0.0.1:8000/admin (admin).

## Push to GitHub
```bash
cd ExploreNepal
git init
git add .
git commit -m "Initial project structure"
git branch -M main
<<<<<<< HEAD
git remote add origin https://github.com/<user>/Explore-Nepal-Website.git
=======
git remote add origin https://github.com/amit7kushwaha/Exploring-Nepal.git
>>>>>>> cd3fdd573df66ea204589529f5e97f551b89297b
git push -u origin main
```
Each member works on a feature branch (e.g. `sujina-itineraries`) and opens a Pull Request.

Team: Tamang Sujina (2401537), Bogati Mamata (2401470), Bhusal Kalpana (2401476), Bhatta Pabitra (2401467), Mahato Amit Kumar (2401455).
<<<<<<< HEAD

## Login
All pages require login. Visitors are sent to /accounts/login/; new users sign up at /accounts/signup/. Admin stays at /admin/.
=======
>>>>>>> cd3fdd573df66ea204589529f5e97f551b89297b
