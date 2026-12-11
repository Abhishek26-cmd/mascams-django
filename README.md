# MaSCAMS - Management Students College Admission Management System

A web app for handling management-quota admissions in a college. Applicants register and apply
online, the admin allots seats by percentage, and the principal and office staff follow the
rank lists and joining.

Built with Python, Django, HTML, CSS, JavaScript and Bootstrap (SQLite database).

## Screenshots

The data in these is made up, and the dates come from a placeholder clock.

| | |
| --- | --- |
| ![Home page](docs/screenshots/01-home.png) | ![Registration](docs/screenshots/02-registration.png) |
| Home page | Registration, step 2 |
| ![Admin dashboard](docs/screenshots/03-admin-dashboard.png) | ![Allotment page](docs/screenshots/04-allotment.png) |
| Admin dashboard | Allotment page |
| ![Rank table](docs/screenshots/05-rank-table.png) | ![Allotment slip](docs/screenshots/06-allotment-slip.png) |
| Rank table | Applicant's allotment slip |

## What it does

**Applicant**
- registers with a user name and password, then fills in the application with photo and signature
- logs in once the admin has approved the account
- sees their application and the allotment slip, and can print both

**Admin**
- manages colleges, departments, courses, notifications, users and user types
- sees and edits applications, and verifies eligibility
- runs the allotment, edits single allotments, or removes them all
- updates joining details

**Principal and Office**
- open the rank table, the join report and the status report
- update joining details

## How the allotment works

1. Applicants are taken from the highest percentage down.
2. Each one gets the first of their three course choices that still has a management seat.
3. If two applicants have the same percentage, first choices are handled before second choices.
4. Running it again only handles applicants who have no allotment yet.
5. Removing an allotment, or setting it to EXCLUDED, gives the seat back to the course.

## Running it (Windows)

```
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

Then open http://127.0.0.1:8000

`seed_data` adds the four user types, one admin login, the college, its departments and a few
courses. It can be run more than once without making duplicates.

Admin login after seeding: `admin` / `admin123`. Change this password before using the project
anywhere other than your own computer.

## Tests

```
python manage.py test
```

## Folders

| Folder | What is in it |
| --- | --- |
| `accounts` | login, logout, users, user types, the role check |
| `applicants` | registration and the admin application page |
| `courses` | colleges, departments, courses |
| `notificationsystem` | admission notifications (dates of the round) |
| `allotments` | allotment logic, rank table, join page and reports |
| `dashboard` | home page, staff dashboard, applicant pages |
| `templates`, `static` | HTML pages, CSS, JavaScript and images |

## Things to know

- Passwords are stored hashed, not as plain text.
- Uploaded photos and signatures go to the `media` folder.
- Only Admin can open the admin pages; each role only sees its own menu.
- It is set up for running on your own computer. `DEBUG` is on and there is a built-in development
  secret key. On a real server, set the environment variables `DJANGO_SECRET_KEY` and
  `DJANGO_DEBUG=0` first.

## Credits

The look of the project is based on two free HTML templates:

- public pages: [Lava Landing Page](https://templatemo.com/tm-540-lava-landing-page) from TemplateMo
- staff and applicant pages: an admin dashboard theme from [BinaryTheme](https://www.binarytheme.com),
  licensed under Creative Commons Attribution 3.0

Bootstrap, jQuery and Font Awesome are used as well.
