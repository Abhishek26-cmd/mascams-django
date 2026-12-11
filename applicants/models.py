from django.db import models
from accounts.models import User
from courses.models import Course


class Application(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Trans', 'Trans'),
    ]
    RELIGION_CHOICES = [
        ('Christian', 'Christian'),
        ('Hindu', 'Hindu'),
        ('Muslim', 'Muslim'),
        ('Others', 'Others'),
    ]
    COMMUNITY_CHOICES = [
        ('General', 'General'),
        ('Muslim', 'Muslim'),
        ('OBC', 'OBC'),
        ('OBH', 'OBH'),
        ('SC/ST', 'SC / ST'),
    ]
    MARITAL_CHOICES = [
        ('Single', 'Single'),
        ('Married', 'Married'),
        ('Widow', 'Widow'),
    ]

    applicantid = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='userid')

    applicantname = models.CharField(max_length=100)
    address = models.TextField()
    pincode = models.CharField(max_length=10)
    email = models.EmailField()
    mobileno = models.CharField(max_length=15)
    dateofbirth = models.DateField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    placeofbirth = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    religion = models.CharField(max_length=20, choices=RELIGION_CHOICES)
    community = models.CharField(max_length=20, choices=COMMUNITY_CHOICES)
    martialstatus = models.CharField(max_length=10, choices=MARITAL_CHOICES)
    taluk = models.CharField(max_length=100)
    district = models.CharField(max_length=100)

    nameoffather = models.CharField(max_length=100)
    nameofmother = models.CharField(max_length=100)
    occupationoffather = models.CharField(max_length=100)
    annualincome = models.PositiveBigIntegerField()

    nameofschool = models.CharField(max_length=200)
    totalmarksscored = models.PositiveIntegerField()
    percentage = models.DecimalField(max_digits=5, decimal_places=2)

    firstoption = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='first_choice_applications', db_column='firstoption'
    )
    secondoption = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='second_choice_applications', db_column='secondoption'
    )
    thirdoption = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='third_choice_applications', db_column='thirdoption'
    )

    photo = models.ImageField(upload_to='applicants/photos/', null=True, blank=True)
    signature = models.ImageField(upload_to='applicants/signatures/', null=True, blank=True)

    eligible = models.BooleanField(default=False)
    verificationdate = models.DateField(null=True, blank=True)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'application'
        ordering = ['-percentage']

    def __str__(self):
        return f"{self.applicantname} ({self.percentage}%)"
