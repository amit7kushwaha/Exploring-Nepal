# Test Cases
| ID | Test | Expected |
|---|---|---|
| TC-01 | Open home page | Published destinations shown |
| TC-02 | Search keyword "Pokhara" | Matching results |
| TC-03 | Filter by region/activity | Filtered list |
| TC-04 | Open destination detail | Details, itineraries, transport, hotels |
| TC-05 | View itineraries | Day-by-day plan |
| TC-06 | Submit valid inquiry | Saved + confirmation |
| TC-07 | Submit invalid inquiry | Validation error |
| TC-08 | Admin login wrong password | Denied |
| TC-09 | Admin edit destination | Saved; Draft hidden from public |
| TC-10 | Admin update inquiry status | Status changes |
Automated: `python manage.py test` (in 4_Implementation).
