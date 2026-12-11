from django.db import models


class Notification(models.Model):
    # the dates of one admission round: apply, three allotments, closing
    notificationid = models.AutoField(primary_key=True)
    notificationdesc = models.CharField(max_length=500)
    dateofapply = models.DateField()
    lastdate = models.DateField()
    dateoffirstallotment = models.DateField()
    dateofsecondallotment = models.DateField()
    dateofthirdallotment = models.DateField()
    closingdate = models.DateField()
    remarks = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        db_table = 'notification'
        ordering = ['-dateofapply']

    def __str__(self):
        return self.notificationdesc
