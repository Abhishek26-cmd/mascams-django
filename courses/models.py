from django.db import models


class College(models.Model):
    collegeid = models.AutoField(primary_key=True)
    collegename = models.CharField(max_length=200)
    address = models.CharField(max_length=200)
    affiliationnumber = models.CharField(max_length=50)
    phonenumber = models.CharField(max_length=20)

    class Meta:
        db_table = 'college'

    def __str__(self):
        return self.collegename


class Department(models.Model):
    departmentid = models.AutoField(primary_key=True)
    departmentname = models.CharField(max_length=100)
    college = models.ForeignKey(
        College, on_delete=models.CASCADE, db_column='collegeid'
    )

    class Meta:
        db_table = 'department'

    def __str__(self):
        return self.departmentname


class Course(models.Model):
    courseid = models.AutoField(primary_key=True)
    coursename = models.CharField(max_length=100)
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, db_column='departmentid'
    )
    noofseats = models.PositiveIntegerField(default=0)
    managementseats = models.PositiveIntegerField(
        default=0,
        help_text="Remaining management-quota seats. Decremented as allotments are made."
    )
    vipseats = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'course'

    def __str__(self):
        return self.coursename
