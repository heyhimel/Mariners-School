from django.db import models
import os

DEPARTMENT_CHOICES = [
    ('deck', 'Deck'),
    ('engine', 'Engine')
]

# ebook table.
class ebook_document(models.Model):
    department = models.CharField(max_length=10,choices=DEPARTMENT_CHOICES,help_text="Select department of your ebooks.")
    title = models.CharField(max_length=100,help_text="must be in 100 charaters")
    thumbnail = models.ImageField(upload_to='ebook_thumbnails/',help_text="please maintain 1:1 ratio")
    file = models.FileField(upload_to='ebook_files/',help_text="Upload your file. It is better to upload small file, which make fast your site.")
    file_type = models.CharField(
        max_length=10,
        editable=False,   #  manually change disable from admin
        blank=True
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        if self.file:  # when admin user will selct the file, this will works
            ext = os.path.splitext(self.file.name)[1]  # ".pdf"
            self.file_type = ext.lstrip(".").lower()    # only "pdf"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.department} at {self.upload_date}"
    

# manual table.
class manual_document(models.Model):
    department = models.CharField(max_length=10,choices=DEPARTMENT_CHOICES,help_text="Select department of your ebooks.")
    title = models.CharField(max_length=100,help_text="must be in 100 charaters")
    thumbnail = models.ImageField(upload_to='ebook_thumbnails/',help_text="please maintain 1:1 ratio")
    file = models.FileField(upload_to='ebook_files/',help_text="Upload your file. It is better to upload small file, which make fast your site.")
    file_type = models.CharField(
        max_length=10,
        editable=False,   #  manually change disable from admin
        blank=True
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        if self.file:  # when admin user will selct the file, this will works
            ext = os.path.splitext(self.file.name)[1]  # ".pdf"
            self.file_type = ext.lstrip(".").lower()    # only "pdf"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.department} at {self.upload_date}"


# handnote table.
class handnotes_document(models.Model):
    department = models.CharField(max_length=10,choices=DEPARTMENT_CHOICES,help_text="Select department of your ebooks.")
    title = models.CharField(max_length=100,help_text="must be in 100 charaters")
    thumbnail = models.ImageField(upload_to='ebook_thumbnails/',help_text="please maintain 1:1 ratio")
    file = models.FileField(upload_to='ebook_files/',help_text="Upload your file. It is better to upload small file, which make fast your site.")
    file_type = models.CharField(
        max_length=10,
        editable=False,   #  manually change disable from admin
        blank=True
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        if self.file:  # when admin user will selct the file, this will works
            ext = os.path.splitext(self.file.name)[1]  # ".pdf"
            self.file_type = ext.lstrip(".").lower()    # only "pdf"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.department} at {self.upload_date}"


# tenchnical_information table.
class tenchnical_information_document(models.Model):
    department = models.CharField(max_length=10,choices=DEPARTMENT_CHOICES,help_text="Select department of your ebooks.")
    title = models.CharField(max_length=100,help_text="must be in 100 charaters")
    thumbnail = models.ImageField(upload_to='ebook_thumbnails/',help_text="please maintain 1:1 ratio")
    file = models.FileField(upload_to='ebook_files/',help_text="Upload your file. It is better to upload small file, which make fast your site.")
    file_type = models.CharField(
        max_length=10,
        editable=False,   #  manually change disable from admin
        blank=True
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        if self.file:  # when admin user will selct the file, this will works
            ext = os.path.splitext(self.file.name)[1]  # ".pdf"
            self.file_type = ext.lstrip(".").lower()    # only "pdf"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.department} at {self.upload_date}"
    

# tenchnical_warnings table.
class tenchnical_warnings_document(models.Model):
    department = models.CharField(max_length=10,choices=DEPARTMENT_CHOICES,help_text="Select department of your ebooks.")
    title = models.CharField(max_length=100,help_text="must be in 100 charaters")
    thumbnail = models.ImageField(upload_to='ebook_thumbnails/',help_text="please maintain 1:1 ratio")
    file = models.FileField(upload_to='ebook_files/',help_text="Upload your file. It is better to upload small file, which make fast your site.")
    file_type = models.CharField(
        max_length=10,
        editable=False,   #  manually change disable from admin
        blank=True
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        if self.file:  # when admin user will selct the file, this will works
            ext = os.path.splitext(self.file.name)[1]  # ".pdf"
            self.file_type = ext.lstrip(".").lower()    # only "pdf"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.department} at {self.upload_date}"
    

# maintenance videos table.
class maintenance_videos_document(models.Model):
    department = models.CharField(max_length=10,choices=DEPARTMENT_CHOICES,help_text="Select department of your ebooks.")
    title = models.CharField(max_length=100,help_text="must be in 100 charaters")
    thumbnail = models.ImageField(upload_to='ebook_thumbnails/',help_text="please maintain 1:1 ratio")
    file = models.FileField(upload_to='ebook_files/',help_text="Upload your file. It is better to upload small file, which make fast your site.")
    file_type = models.CharField(
        max_length=10,
        editable=False,   #  manually change disable from admin
        blank=True
    )
    upload_date = models.DateTimeField(auto_now_add=True)

    def save(self,*args, **kwargs):
        if self.file:  # when admin user will selct the file, this will works
            ext = os.path.splitext(self.file.name)[1]  # ".pdf"
            self.file_type = ext.lstrip(".").lower()    # only "pdf"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} for {self.department} at {self.upload_date}"