# Explore Nepal – Travel & Tourism Website (Group C)

Folder layout follows the **Planning → Analysis → Design → Implementation** (SDLC) format.

```
ExploreNepal/
├── Planning/            System Request, Feasibility, Staffing Plan (RACI), Project Standards, Risk Assessment
├── Analysis/            SRS, Use Case Model, Context Model, RTM
├── Design/              Architecture, Database (ER), UI Wireframes
├── Implementation/      Working Django project  (run it from here)
├── Testing/             Test plan + test cases TC-01..TC-10
├── Final_Documentation/ Report, presentation, repo freeze checklist
├── TEAM_ROLES.md          Who adds which file
├── .gitignore
```

## Run locally
```bash
cd 4_Implementation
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
git remote add origin https://github.com/<user>/Explore-Nepal-Website.git
git push -u origin main
```
Each member works on a feature branch (e.g. `sujina-itineraries`) and opens a Pull Request.

Team: Tamang Sujina (2401537), Bogati Mamata (2401470), Bhusal Kalpana (2401476), Bhatta Pabitra (2401467), Mahato Amit Kumar (2401455).
