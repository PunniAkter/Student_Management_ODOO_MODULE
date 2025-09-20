from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date
import logging

_logger = logging.getLogger(__name__)


class Student(models.Model):
    _name = "sm.student"
    _description = "Student"

    name = fields.Char(string="Name", required=True)
    email = fields.Char(string="Email")
    roll_no = fields.Char(string="Roll No.", readonly=True, copy=False)
    department = fields.Char(string="Department")

    # Extra Features
    dob = fields.Date(string="Date of Birth")
    age = fields.Integer(string="Age", compute="_compute_age", store=True)

    status = fields.Selection(
        [
            ("active", "Active"),
            ("alumni", "Alumni"),
            ("graduated", "Graduated"),
        ],
        string="Status",
        default="active",
    )

    course_ids = fields.Many2many(
        comodel_name="sm.course",
        relation="sm_student_course_rel",
        column1="student_id",
        column2="course_id",
        string="Enrolled Courses",
    )

    course_count = fields.Integer(
        string="Number of Courses",
        compute="_compute_course_count",
        store=True,
    )

    @api.depends("course_ids")
    def _compute_course_count(self):
        for rec in self:
            rec.course_count = len(rec.course_ids)

    @api.depends("dob")
    def _compute_age(self):
        today = date.today()
        for rec in self:
            if rec.dob:
                rec.age = today.year - rec.dob.year - (
                    (today.month, today.day) < (rec.dob.month, rec.dob.day)
                )
            else:
                rec.age = 0

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate Roll No using sequence."""
        for vals in vals_list:
            if not vals.get("roll_no"):
                vals["roll_no"] = self.env["ir.sequence"].next_by_code("sm.student")

        records = super().create(vals_list)

        for rec in records:
            _logger.info("Student created: %s (Roll: %s)", rec.name, rec.roll_no)

        return records

    def action_view_courses(self):
        """Open enrolled courses in list/form view."""
        return {
            "type": "ir.actions.act_window",
            "name": "Enrolled Courses",
            "res_model": "sm.course",
            "view_mode": "list,form",
            "domain": [("id", "in", self.course_ids.ids)],
            "target": "current",
        }


class Course(models.Model):
    _name = "sm.course"
    _description = "Course"

    name = fields.Char(string="Course Name", required=True)
    code = fields.Char(string="Course Code", required=True)
    credit = fields.Float(string="Credit")

    # Extra Feature: Capacity
    capacity = fields.Integer(string="Max Capacity", default=30)

    student_ids = fields.Many2many(
        comodel_name="sm.student",
        relation="sm_student_course_rel",
        column1="course_id",
        column2="student_id",
        string="Enrolled Students",
    )

    student_count = fields.Integer(
        string="Number of Students",
        compute="_compute_student_count",
        store=True,
    )

    @api.depends("student_ids")
    def _compute_student_count(self):
        for rec in self:
            rec.student_count = len(rec.student_ids)

    @api.constrains("student_ids", "capacity")
    def _check_capacity(self):
        for rec in self:
            if rec.capacity and len(rec.student_ids) > rec.capacity:
                raise ValidationError("Course capacity exceeded!")

    def action_view_students(self):
        """Open enrolled students in list/form view."""
        return {
            "type": "ir.actions.act_window",
            "name": "Enrolled Students",
            "res_model": "sm.student",
            "view_mode": "list,form",
            "domain": [("id", "in", self.student_ids.ids)],
            "target": "current",
        }
