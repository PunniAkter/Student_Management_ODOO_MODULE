<img width="1024" height="1536" alt="Demonstration Flow" src="https://github.com/user-attachments/assets/0647ddc6-3704-4c7a-9290-926a24f45ad4" />Student_Management_Module
## Overview
The **Student Management** module is a custom Odoo application that helps manage **students, courses, and enrollments**.
It demonstrates automation, relational modeling, and reporting features in Odoo.
## Features
### Core Features
- Manage **Students** (Name, Roll No, Email, Department, DOB, Age, Status).
- Manage **Courses** (Name, Code, Credit).
- Enroll students in multiple courses (**Many2many relation**).
- Smart Buttons:
- On Student → View Enrolled Courses.
- On Course → View Enrolled Students.
### Extra Features
- **Auto Roll Number**: Generates IDs like `STD0001`, `STD0002`.
- **Age Computation**: Automatically calculates age from Date of Birth.
- **Kanban Views**: Visual cards for Students and Courses.
- **Graph Views**: Analytics (Students by Department, Courses by Enrollment).
- **Search Filters**: e.g., *Has Courses*.
- **PDF Report**: Printable report for Courses.
- **Custom Icon**: Branding in Odoo Apps dashboard.
---
## Steps to Install
1. **Prepare Odoo for Custom Modules**
- Open **services.msc** → set Odoo service from *Automatic* to *Manual*.
- In Odoo folder properties, give **Full Control** permissions.
2. **Configure Python & Odoo**
- Locate Odoo’s `python.exe`.
- Use it to run `odoo-bin` with `odoo.conf`.
3. **Custom Addons Folder**
- Create `custom_addons` inside the Odoo `server` folder.
- Update `odoo.conf`:
```ini
addons_path = c:\program files\odoo 18.0.20250917\server\odoo\addons, C:\Program Files\Odoo 18.0.20250917\server\custom_addons
```
4. **Create Module Folder**
- Inside `custom_addons`, create `student_management`.
- Add `__init__.py` and `__manifest__.py`.
- Add subfolders: `models`, `views`, `data`, `report`, `security`, `static/description`.
5. **Build the Module**
- Define models in `student_course.py`.
- Create views in XML files (`student_views.xml`, `course_views.xml`, `menus.xml`).
- Add `sequence.xml` for auto roll number.
- Define reports in `course_report_templates.xml` & `course_report_actions.xml`.
- Add access rights in `ir.model.access.csv`.
6. **Load the Module**
- Restart Odoo server.
- Login, update the app list, and search for **Student Management**.
- Install the module.
---
## Testing the Module
- **Create Students**: Roll number auto-generated, age computed from DOB.
- **Create Courses**: Define code and credits.
- **Enroll Students**: Add courses via Many2many field.
- **Smart Buttons**: Navigate between related Students and Courses.
- **Graph Views**: View Students by Department, Courses by Enrollment.
- **Kanban Views**: Visual cards with badges.
- **Reports**: Generate PDF Course Report.
---
## Challenges Faced
### 1. Manifest Errors
- Problem: Module failed to install due to wrong manifest keys.
- Solution: Fixed `_manifest_.py` with correct fields (`depends`, `data`, `application=True`, `license`).
### 2. File Permissions (Windows)
- Problem: Odoo couldn’t create custom files.
- Solution: Gave **Full Control** to Odoo folder in properties.
### 3. Dependencies
- Problem: Some Python libraries (like `psycopg2`, `reportlab`) missing.
- Solution: Installed using `pip install -r requirements.txt`.
### 4. Unknown Parse Errors
- Problem: Errors like *Invalid view type* occurred due to wrong XML tags (`tree` vs. `list`).
- Solution: Corrected XML views (tree, form, search, graph, kanban).
### 5. Cron Shutdown Error
- Problem: `psycopg2.InterfaceError: connection already closed` during shutdown.
- Solution: This is a Windows Odoo bug; ignored during dev or set `max_cron_threads=1`.
## Possible Challenges & Solutions
- **Database not connecting** → Check `odoo.conf` PostgreSQL credentials.
- **Custom module not found** → Ensure path is added in `addons_path`.
- **Report not rendering** → Install wkhtmltopdf (already included in Windows Odoo).
- **Computed fields not updating** → Add `store=True` or check `@api.depends`.
- **Kanban deprecation warning** → Replace `kanban-box` with `card` template.
Demonstration flow –
1. Getting Started

Go to Apps → Install Student Management module (with custom icon).

The new menu “Student Management” appears in the top bar.

Under it, you see two main menus:

Students

Courses

2. Student Lifecycle Flow

Create Student

Open Students → New.

Fill in: Name, Email, Department, Date of Birth.

Roll No. is auto-generated (e.g., STD0001).

Age is computed automatically from DOB.

Status defaults to “Active”.

Enroll in Courses

In the student form, go to the Courses tab.

Select multiple courses (Many2many tags).

Course Count updates automatically.

Smart Button

On the header, click “2 Courses” → opens enrolled courses list.

3. Course Lifecycle Flow

Create Course

Open Courses → New.

Fill in: Course Name, Code, Credit.

View Enrolled Students

In the course form, see Enrolled Students tab.

Smart Button shows number of students (e.g., “3 Students”).

4. Analytics Flow

Students by Department

In Students menu → switch to Graph View.

See number of students grouped by department.

Courses by Enrollment

In Courses menu → switch to Graph View.

See which courses have the highest number of students.

Kanban Views

Switch to Kanban for Students or Courses → visually see records with badges.

5. Reporting Flow

Go to Courses.

Click on Print → Course Report.

Generates a PDF report with course details (and enrolled students if extended).

6. Extra Features Flow (Polish)

Auto Roll Number → Sequence ensures unique student IDs.

Computed Age → DOB → Age updates automatically.

Status Field → Manage active/inactive students.

Custom Icon → Module branding in Apps dashboard.

Summary flow -
Auto Roll Number → Sequence ensures unique student IDs.

Computed Age → DOB → Age updates automatically.

Status Field → Manage active/inactive students.

Custom Icon → Module branding in Apps dashboard.
