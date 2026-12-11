from django.db import models
from applicants.models import Application
from courses.models import Course


class Allotment(models.Model):
    STATUS_CHOICES = [
        ('ALLOTED', 'Alloted'),
        ('JOINED', 'Joined'),
        ('EXCLUDED', 'Excluded'),
    ]

    allotmentid = models.AutoField(primary_key=True)
    dateofallotment = models.DateField()
    applicant = models.ForeignKey(
        Application, on_delete=models.CASCADE, db_column='applicantid'
    )
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, db_column='courseid'
    )
    remarks = models.CharField(max_length=500, blank=True, null=True)
    dateofjoin = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ALLOTED')

    class Meta:
        db_table = 'allotment'
        ordering = ['course', '-applicant__percentage']

    def __str__(self):
        return f"Allotment #{self.allotmentid} - {self.applicant.applicantname} -> {self.course.coursename}"
