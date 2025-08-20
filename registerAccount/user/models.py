from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

GENDER_CHOICES = (
    ('M', 'Male'),
    ('F', 'Female'),
)

INCOME_SOURCE_CHOICES = (
    ('Select', 'Select'),
    ('Employed', 'Employed'),
    ('Business', 'Business'),
    ('Student', 'Student'),
    ('Other', 'Other'),
)

class Profile(models.Model):
    
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128) 
    bio = models.TextField(blank=True, null=True)

    
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default=None)
    source_of_income = models.CharField(max_length=20, choices=INCOME_SOURCE_CHOICES, default=None)

    
    hobbies_music = models.BooleanField(default=False)
    hobbies_sports = models.BooleanField(default=False)
    hobbies_travel = models.BooleanField(default=False)
    hobbies_movies = models.BooleanField(default=False)


    income = models.PositiveIntegerField(
        default=20000,
        validators=[MinValueValidator(0), MaxValueValidator(1000000)] 
    )
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(18), MaxValueValidator(120)]
    )

    
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)



    

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

