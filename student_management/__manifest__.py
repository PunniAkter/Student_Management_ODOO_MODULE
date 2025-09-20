# -*- coding: utf-8 -*-
{
    "name": "Student Management",
    "summary": "Manage students, courses, and enrollments",
    "description": """
Student Management Module
=========================

Features:
---------
• Manage Students with details (Name, Roll No, Department, Email, DOB, Age, Status)  
• Manage Courses with Code, Credit, and Capacity  
• Enroll students into multiple Courses (Many2many relation)  
• Auto-generate Roll Numbers with Sequence  
• Validation for Course Capacity  
• Smart buttons for quick navigation  
• Dashboards: Kanban & Graph views  
• Reports and Menus for easy management  
    """,
    "version": "18.0.1.0.0",
    "category": "Education",
    "author": "Punni",
    "website": "https://example.com",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "data/sequence.xml",                  # 👈 NEW (Roll No sequence)
        "views/menus.xml",
        "views/student_views.xml",
        "views/course_views.xml",
        "report/course_report_actions.xml",
        "report/course_report_templates.xml",
    ],
    "images": ["static/description/icon.png"],
    "application": True,
    "installable": True,
    "auto_install": False,
    "license": "LGPL-3",
}
