from django.db import models


class UserType(models.Model):
    # Admin, Applicant, Principal and Office
    usertypeid = models.AutoField(primary_key=True)
    usertypename = models.CharField(max_length=50)

    class Meta:
        db_table = 'usertype'

    def __str__(self):
        return self.usertypename


class User(models.Model):
    # own login table, not django.contrib.auth. passwords are stored hashed
    userid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    approval = models.BooleanField(default=False)
    usertype = models.ForeignKey(
        UserType, on_delete=models.CASCADE, db_column='usertypeid'
    )

    class Meta:
        db_table = 'user'

    def __str__(self):
        return self.username
